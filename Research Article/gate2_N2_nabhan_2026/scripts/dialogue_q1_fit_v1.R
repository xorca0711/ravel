# Descriptive technical well contrasts. Do not treat wells as animals.
suppressPackageStartupMessages({library(limma); library(edgeR)})
out <- commandArgs(TRUE)[1]
ref <- "Research Article/gate2_N2_nabhan_2026/runs/R2_v1"
raw <- "raw_data/GSE307112/Nb3_v1"
read <- function(d,n) read.delim(file.path(d,n),check.names=FALSE,quote="",stringsAsFactors=FALSE)
save_t <- function(x,n) write.table(x,file.path(out,n),sep="\t",quote=FALSE,row.names=FALSE,na="NA")
genes <- read(raw,"mouse_genes.tsv")
libs <- read(raw,"mouse_libraries.tsv")$library
meta <- read(raw,"crosswalk.tsv")
qc <- subset(read(ref,"library_qc.tsv"),species=="mouse")
m <- read(ref,"mouse_normalization.tsv")
meta <- meta[match(libs,meta$library),]
qc <- qc[match(libs,qc$library),]
stopifnot(!anyDuplicated(libs),!anyDuplicated(genes$ID),identical(qc$library,libs),
          identical(libs[qc$detected_genes>=7500],m$library),identical(meta$library,libs),
          !anyDuplicated(paste(meta$deposited_repeat_label,meta$position)))
f <- file(file.path(raw,"mouse_counts.bin"),"rb")
ct <- matrix(readBin(f,integer(),n=nrow(genes)*length(libs),size=4,endian="little"),
             nrow=nrow(genes),byrow=TRUE,dimnames=list(genes$ID,libs))
close(f)
stopifnot(all(colSums(ct)==qc$total_reads))
key <- match(m$library,libs)
stopifnot(all(meta$target[key]==m$target),all(meta$plate[key]==m$plate),
          all(abs(m$effective_library_size-m$total_reads*m$norm_factor)<1e-5))
m$block <- meta$deposited_repeat_label[key]
m$position <- meta$position[key]
sel <- rowSums(ct[,key,drop=FALSE])>0
ct <- ct[sel,key,drop=FALSE]
genes <- genes[sel,]
stopifnot(all(colSums(ct)==m$total_reads))

targs <- c("BECN1","ULK1","ATG16L1","TFEB","LAMP2","XBP1","EIF2AK3","KEAP1","NKX21","TRP53","SLC34A2")
sym <- as.character(genes$symbol)
panel <- subset(read(raw,"panels.tsv"),species=="mouse")
p <- split(panel$gene,panel$program)[c("gastric_maintext","AT2_figure3","AT1_maintext","transition_figure3")]
names(p) <- c("gastric","AT2","AT1","transition")
p$ER <- c("Hspa5","Ddit3","Atf4","Dnajb9","Herpud1","Hsp90b1","Edem1")
p$oxidative <- c("Hmox1","Nqo1","Gclc","Gclm","Srxn1","Txnrd1")
p$transport <- c("Slc20a1","Slc20a2")
p$stress_kinases <- c("Mapk8","Mapk9","Mapk14","Mapk11")
p$axis <- c("Lrrk2","Nkx2-1","Selenbp1","Map2k1","Map2k2","Mapk1","Mapk3")
p$identity <- c("Nkx2-1","Cebpa","Etv5","Napsa","Lamp3","Cldn18")
keyname <- toupper(gsub("-","",sym))
pairs <- subset(read("analysis/research/runs/nb3_binding_v1","matches.tsv"),window==1000 & group=="b" & abs(delta)<=0.1)
stopifnot(nrow(pairs)==349,all(sym[pairs$i]==pairs$gene),all(sym[pairs$j]==pairs$control))
sel <- unique(c(unlist(p),sym[which(keyname %in% targs)]))
idx <- match(sel,sym)
indices <- which(!is.na(idx))
gene <- sel[indices]
ii <- idx[indices]
pmap <- lapply(p,function(x) which(gene %in% x))
stopifnot(length(pmap$gastric)==4)
save_t(data.frame(gene=sel,found=!is.na(idx),rows=vapply(sel,function(h)sum(sym==h,na.rm=TRUE),integer(1))),"coverage.tsv")
sums <- list(); markers <- list(); omissions <- list(); wells <- list(); linked <- list()
for(t in targs){
 plates <- unique(m$plate[m$target==t])
 stopifnot(length(plates)==1)
 for(refname in c("TIGIT","TDTOMATO","joint")){
   ctrl <- if(refname=="joint") c("TIGIT","TDTOMATO") else refname
   keep <- which(m$plate==plates & m$target %in% c(ctrl,t))
   z <- m$target[keep]==t
   stopifnot(sum(z)>=2,sum(!z)>=3)
   design <- cbind(intercept=1,target=as.numeric(z))
   v <- voom(ct[,keep,drop=FALSE],design,lib.size=m$effective_library_size[keep],normalize.method="none",plot=FALSE)
   fc <- lmFit(v,design)$coefficients[,2]
   id <- paste(t,refname)
   header <- data.frame(target=t,plate=plates,reference=refname,n=sum(z),nctl=sum(!z))
   marks <- fc[ii]
   names(marks) <- gene
   markers[[id]] <- data.frame(target=t,reference=refname,gene=gene,logFC=as.vector(marks))
   outrow <- header
   for(k in names(pmap)){
      jj <- setdiff(pmap[[k]],which(keyname[ii]==t))
      outrow[[k]] <- if(length(jj)) median(marks[jj]) else NA_real_
   }
   outrow$self <- median(fc[which(keyname==t)],na.rm=TRUE)
   outrow$positive <- sum(marks[pmap$gastric]>0)
   outrow$paired <- median(fc[pairs$i]-fc[pairs$j])
   sums[[id]] <- outrow
   linked[[id]] <- data.frame(target=t,reference=refname,gene=pairs$gene,control=pairs$control,difference=fc[pairs$i]-fc[pairs$j])
   if(refname!="TIGIT") next
   gg <- ii[pmap$gastric]
   w <- v$weights[gg,,drop=FALSE]
   ew <- (v$E[gg,,drop=FALSE]*w)
   mu <- function(z) rowSums(ew[,z,drop=FALSE])/rowSums(w[,z,drop=FALSE])
   stopifnot(max(abs(mu(z)-mu(!z)-fc[gg]))<1e-6)
   omissions[[t]] <- rbind(data.frame(target=t,type="gene",removed=sym[gg],
      gastric=vapply(gg,function(j) median(fc[setdiff(gg,j)]),numeric(1))),
      data.frame(target=t,type=ifelse(z,"target","control"),removed=m$library[keep],
      gastric=vapply(seq_along(keep),function(j){
          take <- seq_along(keep)!=j
          median(mu(z & take)-mu(!z & take))
      },numeric(1))))
   wells[[t]] <- do.call(rbind,lapply(which(z),function(j){
      ref <- !z & m$block[keep]==m$block[keep[j]]
      data.frame(target=t,plate=plates,block=m$block[keep[j]],library=m$library[keep[j]],
         gastric=if(any(ref)) median(v$E[gg,j]-apply(v$E[gg,ref,drop=FALSE],1,median)) else NA_real_)
   }))
   cat(t, sum(z),sum(!z),"\n")
 }
}
save_t(do.call(rbind,sums),"summary.tsv")
save_t(do.call(rbind,linked),"linked.tsv")
save_t(do.call(rbind,omissions),"omissions.tsv")
save_t(do.call(rbind,wells),"wells.tsv")
save_t(do.call(rbind,markers),"markers.tsv")
capture.output(sessionInfo(),file=file.path(out,"session.txt"))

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
targs <- c("NKX21","BECN1","KEAP1","TRP53","SLC34A2")
controls <- c("TIGIT","TDTOMATO")
sym <- as.character(genes$symbol)
panel <- subset(read(raw,"panels.tsv"),species=="mouse")[,c("program","gene")]
panel <- rbind(panel,data.frame(program="stress",gene=c("Atf4","Ddit3","Hspa5","Xbp1","Atf3","Hmox1","Nqo1","Gclc")))
pgenes <- split(panel$gene,panel$program)
peaks <- read(out,"peak_links.tsv")
# Baseline matching is independent of the seven groups being contrasted.
background <- which(!m$target %in% c(targs,controls))
base <- numeric(nrow(genes))
for(i in background) base <- base+log2(0.5+ct[,i]*1e6/m$effective_library_size[i])/length(background)
eligible <- genes$type=="protein_coding" & !is.na(sym) & nzchar(sym) & !duplicated(sym) &
    !duplicated(sym,fromLast=TRUE) & !sym %in% panel$gene &
    !toupper(gsub("-","",sym)) %in% unique(c(meta$target,"NKX21")) & base>1.5
comp <- which(eligible & !sym %in% peaks$symbol)
stopifnot(length(comp)>0)
links <- list()
for(win in c(1000,2000)) for(cl in c("b","a","c","d")){
    hit <- which(eligible & sym %in% peaks$symbol[peaks[[paste0("near",win)]]==cl])
    if(!length(hit)) next
    near <- vapply(hit,function(i) comp[which.min(abs(base[i]-base[comp]))],integer(1))
    links[[paste(win,cl)]] <- data.frame(window=win,group=cl,gene=sym[hit],control=sym[near],
                baseline=base[hit],delta=base[hit]-base[near],i=hit,j=near)
}
pairs <- do.call(rbind,links)
save_t(pairs,"matches.tsv")
pairs <- subset(pairs,abs(delta)<=0.1)
stopifnot(any(pairs$group=="b" & pairs$window==1000))
res <- loo <- marks <- wells <- checks <- list()
for(t in targs){
    plates <- unique(m$plate[m$target==t])
    stopifnot(length(plates)==1)
    for(cc in list("TIGIT","TDTOMATO",controls)){
        label <- if(length(cc)==2) "joint" else cc
        s <- which(m$plate %in% plates & m$target %in% c(t,cc))
        z <- m$target[s]==t
        id <- paste(t,label)
        stopifnot(sum(z)>=2,sum(!z)>=3)
        design <- cbind(intercept=1,target=as.numeric(z))
        v <- voom(ct[,s,drop=FALSE],design,lib.size=m$effective_library_size[s],normalize.method="none",plot=FALSE)
        fc <- lmFit(v,design)$coefficients[,2]
        if(label=="joint"){
            old <- read(raw,paste0("DE/mouse/",t,".tsv.gz"))
            stopifnot(identical(genes$ID,old$ID))
            gap <- max(abs(old$logFC-fc))
            checks[[t]] <- data.frame(target=t,genes=length(fc),max_abs_difference=gap)
            stopifnot(gap<1e-4)
        }
        primary <- subset(pairs,group=="b" & window==1000)
        ii <- primary$i
        jj <- primary$j
        matched <- function(x) median(x[ii]-x[jj])
        dif <- fc[pairs$i]-fc[pairs$j]
        res[[id]] <- data.frame(target=t,reference=label,plate=plates,n_target=sum(z),n_ref=sum(!z),
                pairs[,1:4],logFC=fc[pairs$i],control_fc=fc[pairs$j],difference=dif)
        marks[[id]] <- do.call(rbind,lapply(names(pgenes),function(p){
           g <- pgenes[[p]]
           data.frame(target=t,reference=label,program=p,gene=g,logFC=fc[match(g,sym)])
        }))
        if(label!="TIGIT") next
        # Hold the full-fit voom weights fixed during case deletion.
        w <- v$weights
        mu <- function(idx) rowSums((w*v$E)[,idx,drop=FALSE])/rowSums(w[,idx,drop=FALSE])
        manual <- mu(z)-mu(!z)
        stopifnot(max(abs(manual-fc))<1e-6)
        profile <- function(i) median(v$E[ii,i]-v$E[jj,i])
        wells[[t]] <- data.frame(contrast=t,m[s,c("library","plate","block","position","target","total_reads")],
                   score=vapply(seq_along(s),profile,numeric(1)))
        loo[[t]] <- do.call(rbind,lapply(seq_along(s),function(i){
            keep <- seq_along(s)!=i
            alt <- mu(z & keep)-mu(!z & keep)
            data.frame(contrast=t,dropped=m$library[s[i]],arm=m$target[s[i]],
                       estimate=matched(fc),omitted=matched(alt),manual_gap=max(abs(manual-fc)))
        }))
        cat(t, "technical wells", sum(z),sum(!z),"\n")
    }
}
save_t(do.call(rbind,res),"effects.tsv")
save_t(do.call(rbind,loo),"omit.tsv")
save_t(do.call(rbind,marks),"markers.tsv")
save_t(do.call(rbind,wells),"wells.tsv")
save_t(do.call(rbind,checks),"archive.tsv")
capture.output(sessionInfo(),file=file.path(out,"session.txt"))

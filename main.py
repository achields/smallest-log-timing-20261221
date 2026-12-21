import os,re,glob
g=os.environ.get;i=g("MAKEFUN_INPUT_DIR","/input");o=g("MAKEFUN_OUTPUT_DIR","/output");f=glob.glob(i+"/*.in")[0];os.makedirs(o,exist_ok=1);open(o+"/"+f.split("/")[-1][:-3]+".out","w").write(str(sum(map(int,re.findall(rb"took=(\d+)ms",open(f,"rb").read())))))

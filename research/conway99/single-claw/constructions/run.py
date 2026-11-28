import subprocess,concurrent.futures
def run(y):
 g,c=y; stem=f'{g}-{c}'
 with open(stem+'.log','w') as f: subprocess.run(['./general',g+'.bin',str(c),stem+'.sol',stem+'.audit'],stdout=f,check=True)
with concurrent.futures.ThreadPoolExecutor(4) as ex:
 list(ex.map(run,[(g,c) for c in [4,5,9,6,8,7] for g in ['D14xC3','S3xC7','F21xC2','F42','D42','cyclic']]))

import base64,sys
s=open("fuente.html").read()
def b(p,m): return f"data:{m};base64,"+base64.b64encode(open(p,"rb").read()).decode()
s=s.replace("{{LOGO}}",b("/home/claude/boceto/logo.webp","image/webp")).replace("{{EASY}}",b("/home/claude/fotos/easy-morado.webp","image/webp")).replace("{{TURBO}}",b("/home/claude/fotos/turbo-clean.webp","image/webp"))
if len(sys.argv)>2: s=s.replace('const PLANILLA={productos:"",config:""};',f'const PLANILLA={{productos:"{sys.argv[2]}",config:"{sys.argv[3]}"}};')
open(sys.argv[1],"w").write(s)

import weasyprint,subprocess
def t(n,css,dir='rtl'):
    h='<html dir=%s><style>@page{size:400px 200px;margin:0}body{margin:0;background:#077}#m{position:absolute;top:0;left:0;right:0;bottom:0}%s</style><div id=m><header><h1>TEST</h1></header><div id=k></div></div>'%(dir,css)
    weasyprint.HTML(string=h).write_pdf('/tmp/%s.pdf'%n);print(n,repr(subprocess.run(['pdftotext','-bbox','/tmp/%s.pdf'%n,'-'],capture_output=True,text=True).stdout.split('<word')[1:2]))
t('a','header{position:absolute;top:0;right:0;width:120px}')
t('b','header{position:absolute;top:0;right:0;width:120px;display:flex}')
t('c','header{position:absolute;top:0;right:0;width:120px;display:flex}','ltr')
t('d','#m{display:flex}header{position:absolute;top:0;right:0;width:120px}')

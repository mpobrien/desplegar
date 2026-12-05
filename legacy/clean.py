import re,json
def clean(s):
    s=s or ''
    s=re.sub(r'\.banner\{.*?\}\.banner-language\{\}\.banner-hook-name\{float:right;\}','',s,flags=re.S)
    s=s.replace('wordreference.com','')
    s=re.sub(r'^\s*es\s*$','',s,flags=re.M)
    s=re.sub(r'\n\s*\n+','\n',s).strip()
    return s

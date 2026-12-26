# private.py: takes personal details out of published names. Doctors' and advocates' own names become the kind of place ("Dental clinic"), named homes lose their name, phone numbers and mail addresses go. Public institutions named after somebody stay.
import re
PER=re.compile(r"\b(dr|drs|doctor|adv|advocate|ca)\b\.?\s*[a-z]|’s (residence|house|home|bungalow)\b|'s (residence|house|home|bungalow)\b|\bresidence of\b|डॉ|\bvaidya\b.*clinic",re.I)
KEEP=re.compile(r"municipal|general hospital|lal path ?labs|batra|reddy|vid[h]?yalay|college|school|university|institute|museum|memorial|auditorium|hall\b|garden|udyan|maidan|ground|park\b|chowk|marg\b|road\b|path\b|station|library|statue|temple|nagar|society|chs\b|kridangan|stadium|bhavan|smarak|complex|market|bus |colony|building|tower|foundation|trust",re.I)
CON=re.compile(r"\+?\b(?:91[ -]?)?[6-9]\d{4}[ -]?\d{5}\b|\b0?22[ -]?\d{4}[ -]?\d{4}\b|\S+@\S+\.\S+")
KIND=((r'dent','Dental clinic'),(r'hospital','Hospital'),(r'lab|diagnos','Pathology lab'),(r'health|medic|surg|doctor|care|clinic|pediat|eye','Clinic'))
def name(n,kind=''):
    if not isinstance(n,str):return n
    m=CON.sub('',n).strip(' -,:|/') if CON.search(n) else n
    if PER.search(m) and not KEEP.search(m) or n and not m:return next((w for k,w in KIND if re.search(k,kind)),'')
    return m
def places(P):
    k=0
    for q in P:
        a=name(q[0],q[1] if isinstance(q[1],str) else '')
        k+=a!=q[0];q[0]=a
    return k
def buildings(B):
    k=0
    for b in B:
        a=name(b[4])
        if a!=b[4]:b[4]=a;k+=1
    return k

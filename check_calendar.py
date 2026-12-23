"""calendar.json 검사. 통과해야만 올린다.  사용: python3 check_calendar.py [이전 calendar.json]"""
import json,re,sys
from datetime import date
DAY=re.compile(r'\d{4}-\d{2}-\d{2}\Z');HM=re.compile(r'([01]\d|2[0-3]):[0-5]\d\Z')

def check(x,old=None):
    e=[]
    if set(x)!={'schema','revision','updated','covers_until','closed','special'}:return ['항목 이름이 다름']
    if x['schema']!='KRX_CALENDAR_V1' or type(x['revision']) is not int:e.append('schema/revision')
    def day(k):
        if not (isinstance(k,str) and DAY.match(k)):e.append('날짜 모양: %r'%(k,));return None
        try:d=date.fromisoformat(k)
        except ValueError:e.append('없는 날짜: '+k);return None
        if d.weekday()>4:e.append('주말: '+k)
        if k>x['covers_until']:e.append('기간 밖: '+k)
        return d
    day_ok=[day(k) for k in x['closed']]
    for k,v in x['special'].items():
        day(k)
        if k in x['closed']:e.append('휴장일과 겹침: '+k)
        if set(v)!={'open','close','reason','status'} or not HM.match(str(v['open'])) or not HM.match(str(v['close'])):e.append('시간 모양: '+k);continue
        if not '09:00'<=v['open']<='11:00' or not '12:00'<=v['close']<='17:00':e.append('시간 범위: '+k)
        if v['status'] not in ('official','expected'):e.append('status: '+k)
    months={}
    for d in day_ok:
        if d:months[(d.year,d.month)]=months.get((d.year,d.month),0)+1
    if any(n>7 for n in months.values()):e.append('한 달 휴장일이 7일을 넘음')
    if old:
        if x['revision']!=old['revision']+1:e.append('revision은 이전 +1')
        gone=[k for k in old['closed'] if k not in x['closed'] and k>=x['updated']]
        if gone:e.append('지워진 휴장일(공지로 확인 필요): '+', '.join(gone))
        n=len(set(x['closed'])^set(old['closed']))+sum(x['special'].get(k)!=old['special'].get(k) for k in set(x['special'])|set(old['special']))
        if n>3 and x['covers_until']==old['covers_until']:e.append('한 번에 %d일 바뀜(3일까지)'%n)
    return e

if __name__=='__main__':
    load=lambda p:json.load(open(p,encoding='utf-8'))
    r=check(load('calendar.json'),load(sys.argv[1]) if len(sys.argv)>1 else None)
    print('\n'.join('오류 '+s for s in r) or '통과');sys.exit(bool(r))

# V11389 · Cách tái lập bằng dữ liệu được phép đọc

[Trở lại báo cáo](REPORT_V11389.md) · [Bảng phiếu và điểm](../HERMES_REPORTS/H0160-CC_TRA_LOI_H0186_20261220/PHIEU_WEBAPP.csv) · [Dấu tệp](../HERMES_REPORTS/H0160-CC_TRA_LOI_H0186_20261220/DAU_TEP.csv).

Phép kiểm dùng bản đồng bộ lúc 10:12:24 và bảng học tạo rạng sáng 20/12. Không công bố bản ghi thô, văn bản yêu cầu, thông tin tài khoản hoặc tệp mô hình. Băm dùng để nhận diện tệp. Không coi dấu tệp là bằng chứng tính đúng của kết quả.

| Công bố | SHA-256 của tệp đã đọc |
|---|---|
| Bình Định 19/11 PDF | af36817b5e4ee2559979d46bba6d2cfc177d330b55efa250c676e7544c016607 |
| Bình Phước 21/11 ảnh | 2819ceaf7552b8b3f069716cf548e0bc8b7708962afc1cadf0e5143fbcb24f66 |
| Bình Định 17/12 PDF | 9588ad3f4a000c7af0a9f3676c7a5fabeacfc1f1b71988522e4f8e388fc05bc8 |

Ba hàng cases chép tay từ ba công bố theo thứ tự giải tám đến đặc biệt, giữ số 0 đầu. Chỉ số tính từ 0. Mỗi lần so chỉ thay đúng bảng của đài đang xét trong bộ nhớ. Nếu nguồn mới thay đổi hoặc có khác biệt khác, phép kiểm sẽ dừng. Phương pháp không suy ra ai đã sửa hoặc nguyên nhân.

Khối Python dưới đây là bản ghi cách kiểm trong báo cáo. Dùng Python chuẩn ở thư mục gốc của dự án với đối số thứ nhất là thư mục chứa ZIP H0188. Đối số thứ hai tùy chọn là thư mục chứa ba CSV đã được cấp quyền đọc. Không giải nén hay chạy mã bên trong ZIP. Máy kiểm lần này đọc bốn cột cần thiết từ bảng trên WebApp và đối SHA-256 trước khi so. Khi kiểm lại, đối chiếu với DAU_TEP.csv để biết có cùng ảnh hay không. Bộ kiểm từ chối bản đồng bộ quá 6 giờ. Lượt khác có thể cho số khác nếu kho đã đổi. Để truy vết, đối chiếu bản ghi của lượt này và mốc Git.

- Phần chấm ngày giữ đúng nhãn riêng cho từng sản phẩm. Dữ liệu ngày 17 tách khỏi đối chiếu H0189.
- Phần D2 và C3 kiểm bản ghi còn lưu, có chỉ ra nhánh chạy lại. Phần kiểm điểm mô phỏng phép nhân trên trọng số đã ghi, không chạy lại dự đoán. Gói ngày 17–19 không có lý do loại ở bước sau danh sách cho phép.
- Phần kiểm bảng học lấy đúng dòng gốc làm mốc, rồi buộc thứ tự đài tăng và giảm bên trong từng ngày. Quy tắc dừng sau 35 hoặc 70 dòng giữ nguyên. Một dòng đổi là một giá trị cross_region_momentum trên cùng ngày, miền và đuôi. Không cộng các cột khác, không dùng làm kết quả dự đoán.
- Dấu tệp mô hình lấy bằng cách đọc byte SHA-256 tại chỗ, không nạp trọng số. Đối mã nguồn, chuyển CRLF thành LF trước khi băm hai phía. Mốc máy đang hoạt động được đọc riêng. Giờ trong scheduler_logs cộng 7, các trường có múi giờ giữ nguyên.

Các khối dưới đây chạy nối tiếp theo thứ tự trong cùng một phiên Python chỉ đọc.

## 1. Đọc bản đồng bộ và chấm sáu phiếu

```python
from pathlib import Path
import datetime as dt, sqlite3, hashlib, json, collections, re, sys, csv, io, zipfile
m=json.loads(Path('artifacts/live_sync/latest_manifest.json').read_text('utf8'))
ts=dt.datetime.fromisoformat(m['sync_completed_at'])
assert m['status']=='ok' and 0<=(dt.datetime.now(ts.tzinfo)-ts).total_seconds()<=21600
files={f['label']:f for f in m['files']}
p=Path(files['production_db']['pulled_snapshot']['path'])
assert not Path(str(p)+'-wal').exists()
db=sqlite3.connect(p.as_uri()+'?mode=ro&immutable=1',uri=True)
db.row_factory=sqlite3.Row
db.execute('pragma query_only=ON')
db.execute('pragma trusted_schema=OFF')
def q(sql,*a):return [dict(x) for x in db.execute(sql,a)]
def draws(d,r):
    return {i['station']:json.loads(i['prizes_json']) for i in q(
        'select station,prizes_json from lottery_results where date=? and region=?',d,r)}
def nums(a):
    return [str(n) for v in a.values() for n in (v if isinstance(v,list) else [v])]
def calc(st,cap,x2,x3,bc):
    tails=[collections.Counter(n[-2:] for n in nums(a)) for a in st.values()]
    b,c=(sum(t[x] for t in tails) for x in cap)
    def xi(x):
        if not x:return 'N/A'
        return 'WIN' if any(set(x)<=set(t) for t in tails) else 'LOSE'
    return [sum(sum(t.values()) for t in tails),b,c,xi(x2),xi(x3),
        'WIN' if any(n[-3:]==bc for a in st.values() for n in nums(a) if len(n)>=3) else 'LOSE']
def bundle(d,r):
    one,=q("select * from final_bundles where date=? and region=? and status='ACTIVE'",d,r)
    return one
with zipfile.ZipFile(Path(sys.argv[1])/'H0188_BAO_CAO_VA_KIEM_TOAN.zip') as z:
    h=json.loads(z.read('H0184_PHIEU_DA_DOI_CHIEU.json'))['phieu_chot']
a=[i for i in h if i['ngay'] in ('2026-12-18','2026-12-19')]
assert len(a)==len({(i['ngay'],i['mien']) for i in a})==6
for i in a:
    d,r=i['ngay'],i['mien']
    assert i['tao']<=i['bien_nhan']<i['han']
    st=draws(d,r)
    v=calc(st,i['cap'],i['xien2'],i['xien3'],i['ba_cang'])
    n,b,c=v[:3]
    assert [n,b>0,c>0,(b>0)+(c>0)]==[i[k] for k in ['so_giai','bt_win','phu_win','lo2_hits']]
    t=bundle(d,r)
    w=calc(st,json.loads(t['lo2']),json.loads(t['xien2']),json.loads(t['xien3'] or 'null'),t['lo3'])
    labels=['WIN' if w[1] else 'LOSE',['LOSE','PARTIAL','WIN'][(w[1]>0)+(w[2]>0)],w[5],w[3],w[4]]
    assert labels==[t[k+'_status'] for k in ('bach_thu','lo2','lo3','xien2','xien3')]
    print(d,r,*i['cap'],i['bien_nhan'][11:19],*v,'|',*w, *labels)
print([sum(i[k] for i in a) for k in ['cuoc','thang','pl']])
```

## 2. Đối chiếu công bố, nguồn ghép và thành phần trùng

```python
cases=[
('2026-11-19','MT','Bình Định',17,'66 638 9850 4998 9476 2200 99900 83419 83913 11059 70974 77926 94017 27540 56592 64876 08554 690593'),
('2026-11-21','MN','Bình Phước',14,'71 674 0962 6322 5820 9477 55217 03051 31577 96276 38573 25502 62167 89817 09269 20310 25506 025502'),
('2026-12-17','MT','Bình Định',17,'23 444 4712 5926 4970 0956 52590 21154 48714 16462 12471 41540 06662 01384 58966 39841 93047 443472')]
for d,r,s,k,printed in cases:
    st=draws(d,r)
    actual=nums(dict(sorted(st[s].items(),key=lambda x:
        ['tám','bảy','sáu','năm','tư','ba','nhì','nhất','Đặc Biệt'].index(x[0].split(' ',1)[1]))))
    assert len(actual)==len(printed.split())==18
    diff=[j for j,v in enumerate(actual) if v!=printed.split()[j]]
    assert diff==[k]
    test={**st,s:{'all':printed.split()}}
    t=bundle(d,r)
    args=[json.loads(t[c] or 'null') for c in ['lo2','xien2','xien3']]+[t['lo3']]
    vals=[calc(z,*args) for z in [st,test]]
    print(d,s,actual[k],printed.split()[k],vals)
    tails=[collections.Counter(n[-2:] for a in z.values() for n in nums(a)) for z in [st,test]]
    changed={u:tuple(z[u] for z in tails) for u in [actual[k][-2:],printed.split()[k][-2:]]}
    print(changed)
    for row in q('select ai_model,main_numbers,run_source,late,created_at from predictions where date=? and target_region=?',d,r):
        for u in json.loads(row['main_numbers'] or '[]'):
            if u in changed:print(row['ai_model'],u,row['run_source'],row['late'],row['created_at'])
def parsed(x):
    try:return json.loads(x or '{}') or {}
    except ValueError:return {}
def overlap():
    rec=collections.defaultdict(dict)
    for a in q("""select date,target_region,ai_model,analysis_text,main_numbers,created_at,
        run_source,late from predictions where date between '2026-09-14' and '2026-12-17'
        and ai_model in ('combo-super','smart-ensemble','smart-ml')"""):
        rec[(a['date'],a['target_region'])][a['ai_model']]=a
    counters={r:collections.Counter() for r in ('MN','MT','MB')}
    for (d,r),items in rec.items():
        c=counters[r]
        s=items['smart-ensemble']
        t=items['smart-ml']
        j=parsed(s['analysis_text'])
        a=json.loads(s['main_numbers'] or '[]')
        b=json.loads(t['main_numbers'] or '[]')
        x=set(j.get('models_used') or [])=={'xgboost','rf'}
        c['n']+=1
        c['linked']+=int(bool(j.get('models_used')))
        c['xgb_rf']+=int(x)
        c['nonempty']+=int(bool(a and b))
        c['ordered']+=int(bool(a) and a==b)
        c['same']+=int(bool(a) and set(a)==set(b))
        c['intersection']+=int(x and bool(a) and set(a)==set(b))
        c['same_order_intersection']+=int(x and bool(a) and a==b)
        c['late_flag']+=int(bool(s['late'] or t['late']))
        c['after_cutoff']+=int(max(s['created_at'],t['created_at'])[11:19]>={'MN':'15:45:00','MT':'16:58:00','MB':'17:58:00'}[r])
        c['rerun']+=int(any('rerun' in (p['run_source'] or '') for p in (s,t)))
        c['combo_ref']+=int(bool(parsed(items['combo-super']['analysis_text']).get('nguon_chinh_thuc')))
    for r,c in counters.items():print(r,dict(c))
overlap()
```

## 3. Kiểm nguồn Combo, ngưỡng và nhật ký

```python
def combo_check():
    coverage=collections.Counter()
    for a in q("""select date,target_region,analysis_text from predictions where date
        between '2026-09-14' and '2026-12-19' and ai_model='combo-super' order by date,target_region"""):
        u=parsed(a['analysis_text'])
        if not u.get('nguon_chinh_thuc'): continue
        sources={**u['ml_models_actual'],**u['ai_models']}
        voters=u['number_voters']
        coverage['cells']+=1
        coverage['model_lists']+=len(sources)
        coverage['input_repeats']+=sum(len(l)-len(set(l)) for l in sources.values())
        coverage['voter_repeats']+=sum(len(l)-len(set(l)) for l in voters.values())
        coverage['source_missing']+=int(set(sources)!=set(u['nguon_chinh_thuc']))
        coverage['no_AI']+=int(not u['ai_models'])
        if a['date']=='2026-12-19':
            print(a['target_region'],list(sources),sum(map(len,sources.values())),
                len(set(x for l in sources.values() for x in l)),sum(map(len,voters.values())),len(voters))
    print(dict(coverage))
combo_check()
for r in ('MN','MT','MB'):
    ctr=collections.Counter()
    for a in q("""select date,model_count,source_predictions_json from final_bundles
         where date between '2026-09-14' and '2026-12-19' and region=? and status='ACTIVE'
         order by date""",r):
        src=parsed(a['source_predictions_json'])
        ctr['total']+=1
        ctr['max_models']=max(ctr['max_models'],a['model_count'])
        ctr['has_log']+=int('model_exclusion_reasons' in src)
        ctr['cap_drop']+=int(any(x.get('reason')=='max_voters_cap' for x in src.get('model_exclusion_reasons',[])))
        if a['date']>='2026-12-01':
            ctr[(src.get('bt_gate_threshold'),src.get('wr_gate_threshold'))]+=1
        if a['date']>='2026-12-17':ctr[src.get('lo3_method')]+=1
    for a in q("""select date,analysis_text from predictions
         where date between '2026-09-14' and '2026-12-19' and target_region=? and ai_model='combo-super'
         order by date""",r):
        u=parsed(a['analysis_text'])
        if not u.get('nguon_chinh_thuc'):continue
        weights=u.get('model_win_rates',{})
        if not weights:ctr['missing']+=1;continue
        ran=round(max(weights.values())-min(weights.values()),4)
        ctr['above' if ran>5 else 'equal' if ran==5 else 'below']+=1
        if a['date']=='2026-12-19':
            print(r,weights,ran)
    print(r,dict(ctr))
print(q("""select count(*) n,max(strength) hi from predictions where date between
    '2026-12-17' and '2026-12-19' and target_region='MB'"""))
print(q("""select region,station,count(distinct id) n,sum(is_active) active from pattern_rules
    group by region,station"""))
print(q("""select region,day_of_week,count(distinct id) n from pattern_rules
    group by region,day_of_week"""))
print(q("""select region,status,count(*) n,min(created_at) started,max(created_at) finished
    from training_history where date='2026-12-20' group by region,status"""))
for d in ('2026-11-19','2026-11-21','2026-12-17','2026-12-19'):
    for a in q("""select datetime(log_time,'+7 hours') t, message m from scheduler_logs
        where datetime(log_time,'+7 hours') between ? and ?
        and (message like '%Snapshot MB:%' or message like '%Re-predict MB lstm%'
        or message like '%Fresh tails:%' or (job_name='t10_chot' and message like '% BT=%'))
        order by log_time""",d+' 15:30',d+' 18:00'):
        print(a['t'],re.findall(r"(?:BT=|[a-z-]+=|lstm: |Fresh tails: )(\d\d|\[[\d, ']+\])",a['m']))
    t=bundle(d,'MB')
    print(t['lo2'],json.loads(t['source_predictions_json'])['ranked_numbers'][:2])
```

## 4. Kiểm từng hệ số và vị trí

```python
def inspect_vote(d,r):
    cutoff={'MN':'15:45','MT':'16:58','MB':'17:58'}[r]
    t=bundle(d,r)
    s=json.loads(t['source_predictions_json'])
    comps={(a['model'],b['number']):a for b in s['score_breakdown'] for a in b['components']}
    rows=q("select * from predictions where date=? and target_region=? order by ai_model",d,r)
    start=str(dt.date.fromisoformat(d)-dt.timedelta(days=30))
    prior=q("""select * from predictions where date>=? and date<? and target_region=?
        and status in ('WIN','PARTIAL','LOSE')""",start,d,r)
    out=[]
    count=collections.Counter()
    totals=collections.Counter()
    for model in sorted(set(s['model_bt'])|set(s['model_wr'])|{i['ai_model'] for i in rows}):
        hist=[i for i in prior if i['ai_model']==model]
        n=len(hist)
        b=s['model_bt'].get(model,{})
        w=s['model_wr'].get(model,{})
        h=sum(1 for i in hist if json.loads(i['main_numbers'] or '[]') and
            json.loads(i['main_numbers'])[0] in json.loads(i['hit_numbers'] or '[]'))
        win=sum(i['status']=='WIN' for i in hist)
        part=sum(i['status']=='PARTIAL' for i in hist)
        empty=sum(not json.loads(i['main_numbers'] or '[]') for i in hist)
        late=sum((i['late'] or 0)!=0 or i['created_at'][11:16]>=cutoff for i in hist)
        again=sum('rerun' in (i['run_source'] or '') for i in hist)
        last=max((i['verified_at'] or '' for i in hist),default='')
        numsbt=[h,n,round(h/n*100,1) if n else None]
        record=[b.get('bt_hits'),b.get('total'),b.get('bt_rate')]
        wr=round((win+part*.5)/n*100,1) if n else None
        ok=numsbt==record and w.get('win_rate')==wr
        if not ok:print('check',d,r,model,numsbt,record,wr,w)
        head=[d,r,model,start,n,empty,late,again,last[:19],h,win,part,b.get('bt_rate'),w.get('win_rate'),
            b.get('bt_weight'),w.get('weight'),int(ok)]
        have=[i for i in rows if i['ai_model']==model]
        assert len(have)<=1
        if not have:
            out.append(head+['only_history'])
            continue
        a=have[0]
        assert last<a['created_at'] and a['created_at'][11:16]<cutoff and not a['late']
        nums=json.loads(a['main_numbers'] or '[]')
        assert 1<=len(nums)<=2 and len(set(nums))==len(nums)
        run=a['run_source']
        v=a['verdict']
        fw=b['bt_weight'] if b['total']>=5 else w['weight']
        st=a['strength']/10
        vr=1.5 if v in ('CHOT_HA','CHOT') else (.7 if b['bt_rate']>=25 or w['win_rate']>=38 else .4) if v in ('SKIP','BO_QUA') else 1
        lane=(1.15 if run=='rerun_post_mn' else .95 if run=='ai_chain' else 1) if r=='MT' else 1
        pos=round((.75 if r=='MN' else .82)+(.05 if b['bt_rate']>=25 or w['win_rate']>=40 else 0),2)
        eligible=model!='combo-no-token'
        assert not s.get('model_exclusion_reasons')
        g=s['gate_diagnostics'].get(model,{})
        line=head+[run,a['created_at'][11:19],cutoff,a['verified_at'][11:19],v,a['strength'],a['late'],
            s['bt_gate_threshold'],s['wr_gate_threshold'],g.get('reason','off' if eligible else 'outside')]
        if not eligible:
            out.append(line+['','','','','',nums[0],'','excluded',nums[1] if len(nums)>1 else '','','excluded'])
            continue
        count['models']+=1
        line+=[fw,round(st,4),vr,lane,pos]
        for j,x in enumerate(nums):
            score=fw*st*vr*lane*(pos if j else 1)
            totals[x]+=score
            a1=comps.get((model,x))
            if a1:
                assert abs(a1['score']-score)<=.000051,(d,r,model,x,score,a1)
                count['saved']+=1
            else:count['reconstructed']+=1
            line+=[x,round(score,6),a1['score'] if a1 else 'not_in_detail']
        out.append(line)
    assert count['saved']==len(comps)
    assert count['models']==t['model_count']
    for x in s['ranked_numbers']:
        assert abs(totals[x['number']]-x['score'])<.000051,(d,r,x,totals[x['number']])
    print(d,r,dict(count),len(totals),t['lo2'],totals.most_common(2))
    return out
headers='date region model from n empty late_or_after_cutoff rerun last_verified_VN bt_hits win partial bt_pct wr_pct bt_weight wr_weight rates_match run_source created_VN cutoff_VN verified_VN verdict strength late bt_gate wr_gate gate effective strength_factor verdict_factor lane_factor secondary_factor primary primary_raw primary_saved secondary secondary_raw secondary_saved'.split()
vote_rows=[line for d in ('2026-12-17','2026-12-18','2026-12-19') for r in ('MN','MT','MB') for line in inspect_vote(d,r)]
```

## 5. So cột liên miền và nhãn học

```python
def compare_ml(data):
    report={}
    for r,adj in [('MN',['MT']),('MT',['MN','MB']),('MB',['MT'])]:
        rows=data[r]
        groups=collections.defaultdict(dict)
        for d,x,hit,value in rows:
            groups[d][str(x).zfill(2)]=(int(hit),float(value))
        stats=collections.Counter()
        mismatches=[]
        for d,g in groups.items():
            st=draws(d,r)
            real={n[-2:] for a in st.values() for n in nums(a)}
            for x,(h,_) in g.items():
                stats['rows']+=1
                stats['label_diff_db']+=int((x in real)!=h)
                for cd,cr,s,k,prizes in cases:
                    if r==cr and d==cd:
                        alt={**st,s:{'all':prizes.split()}}
                        if (x in {n[-2:] for a in alt.values() for n in nums(a)})!=h:
                            mismatches.append((d,x,h))
            where='region IN ('+','.join('?'*len(adj))+') AND date < ?'
            lim=35*len(adj)
            def sel(order):
                return q('SELECT prizes_json FROM lottery_results WHERE '+where+
                    ' ORDER BY date DESC'+order+' LIMIT ?',*adj,d,lim)
            def calc_cross(lst):
                c=collections.Counter()
                for item in lst:
                    c.update({n[-2:] for n in nums(json.loads(item['prizes_json']))})
                return {x:round(c[x]/max(c.values()),3) for x in g}
            v,asc,desc=[calc_cross(sel(o)) for o in ('',',station ASC',',station DESC')]
            stats['diff_saved']+=sum(value!=v[x] for x,(_,value) in g.items())
            stats['diff_order']+=sum(asc[x]!=desc[x] for x in g)
            stats['days_sensitive']+=int(asc!=desc)
            dates=q('SELECT date,count(*) n FROM lottery_results WHERE '+where+
                ' GROUP BY date ORDER BY date DESC LIMIT 30',*adj,d)
            for j,y in enumerate(dates,1):
                lim-=y['n']
                if lim<=0:
                    stats['span_'+str(j)]+=1
                    stats['partial']+=int(lim<0)
                    break
        report[r]=[len(groups),min(groups),max(groups),dict(stats),mismatches]
    return report

print('rows',len(vote_rows),sum(i[16] for i in vote_rows))
for row in vote_rows:
    print(dict(zip(headers,row)))
if len(sys.argv)>2:
    data={}
    for region in ('MN','MT','MB'):
        p=Path(sys.argv[2])/('meta_training_'+region+'.csv')
        print(region,hashlib.sha256(p.read_bytes()).hexdigest())
        with p.open(encoding='utf-8-sig') as f:
            data[region]=[[i['date'],i['tail'],i['hit'],i['cross_region_momentum']] for i in csv.DictReader(f)]
    print(compare_ml(data))
```

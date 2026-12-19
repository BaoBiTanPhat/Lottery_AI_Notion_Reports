# Kiểm lại dữ liệu H0159-CC và V11384

Bản ghi phép tính chỉ đọc, thực hiện từ gốc kho riêng trên bản đồng bộ hoàn tất 19/12/2026 23:38:11 giờ Việt Nam. Dùng Python với thư viện chuẩn. Tệp này là tài liệu, không có mã chạy trên ứng dụng. Cần bản gốc cùng mốc để tái lập. Cổng tuổi từ chối đo mới khi quá 6 giờ. Không làm mới ngày của bản cũ. Chỉ xuất cột phục vụ đối chiếu. Đầu ra CSV dùng thư mục tạm riêng. Trong B4 số được lưu có thể bắt đầu bằng 0, cần mở cột dưới dạng văn bản.

Trong G3, ngày là ngày đích. Giờ không kèm múi đọc theo giờ Việt Nam. Chỉ dùng dòng có số, trước hoặc đúng hạn. Loại lượt muộn, thiếu phiếu không tính thua. Cặp cần hai số phân biệt. Tỷ lệ có ít nhất một trúng và tỷ lệ trúng cả cặp có cùng mẫu số. TOTAL theo bản ACTIVE lưu trong kho. created_at là giờ tạo, không chứng minh mọi sửa đổi sau đó đều xảy ra trước hạn. Kiểm đủ đài, số giải và khớp trạng thái BT cùng trúng đủ cặp với bản lưu. Không xác nhận độc lập từng giải ngoài webapp.

A1 và A2 mô tả độ phủ nhật ký, không suy ra tất cả đều là phiếu đã phát. Ghi nhận theo ngày đích, không lấy ngày commit thay ngày chạy. Câu truy vấn số mẫu D1 dùng lịch sử đã chấm trong kho hiện tại. Đây là phép đối chiếu hồi cứu, không chứng minh trạng thái DB từng giây. Không kiểm định tăng tỷ lệ, không chọn phương pháp hoặc so sánh hiệu quả trong/ngoài mẫu.

```python
from pathlib import Path
import tempfile
e=Path(tempfile.mkdtemp(prefix="audit-"))
print(e)
from pathlib import Path
import datetime as dt,json,hashlib,sqlite3,collections
m=json.loads(Path('artifacts/live_sync/latest_manifest.json').read_text())
t=dt.datetime.fromisoformat(m['sync_completed_at'])
assert m['status']=='ok' and 0<=(dt.datetime.now(t.tzinfo)-t).total_seconds()<=21600
f={i['label']:i for i in m['files']}
p=Path(f['production_db']['pulled_snapshot']['path'])
trace=Path(f['prediction_trace']['pulled_snapshot']['path'])
a=sqlite3.connect(p.as_uri()+'?mode=ro&immutable=1',uri=True)
a.execute('pragma query_only=on')
a.execute('pragma trusted_schema=off')
import csv,re,ast
for key,path in [('production_db',p),('prediction_trace',trace)]:
 with path.open('rb') as fp: assert hashlib.file_digest(fp,'sha256').hexdigest()==f[key]['remote']['sha256']==f[key]['pulled_snapshot']['sha256']
assert not Path(str(p)+'-wal').exists()
def save(name,cols,rows):
 with (e/(name+'.csv')).open('w',encoding='utf-8-sig',newline='') as fp:
  w=csv.writer(fp)
  w.writerow(cols.split())
  for row in rows:
   assert not any(str(x)!="=" and str(x).startswith(('=','+','-','@')) for x in row),row
   w.writerow(["EQ" if x=="=" else x for x in row])
def timely(d,r,s):
 stamp=dt.datetime.fromisoformat(s)
 if stamp.tzinfo:stamp=stamp.astimezone(t.tzinfo).replace(tzinfo=None)
 return stamp<=dt.datetime.fromisoformat(d+' '+{'MN':'15:45','MT':'16:58','MB':'17:58'}[r])
period="date between '2026-10-21' and '2026-12-19'"
tails=collections.defaultdict(set)
stations=collections.Counter()
for d,r,pr in a.execute('select date,region,prizes_json from lottery_results where '+period):
 nums=[str(z) for x in json.loads(pr).values() for z in (x if isinstance(x,list) else [x])]
 assert len(nums)==(27 if r=='MB' else 18) and all(z.isdigit() and len(z)>=2 for z in nums)
 tails[d,r].update(z[-2:] for z in nums)
 stations[d,r]+=1
assert len(stations)==180
for (d,r),n in stations.items():
 w=dt.date.fromisoformat(d).weekday()
 assert n=={'MN':3+(w==5),'MT':2+(w in (3,5,6)),'MB':1}[r],(d,r,n)
stats=collections.defaultdict(collections.Counter)
seen=set()
def grade(d,r,model,ns,src):
 assert (d,r,model) not in seen
 seen.add((d,r,model))
 assert ns and all(re.fullmatch('[0-9]{2}',n) for n in ns),ns
 two=len(ns)>=2 and ns[0]!=ns[1]
 hits=[n in tails[d,r] for n in ns[:2]]
 for rr in (r,'ALL'):
  for grp in ('main','with_fallback') if src!='fallback' else ('with_fallback',):
   c=stats[grp,model,rr]
   c['n']+=1
   c['bt']+=hits[0]
   if two:
    c['k']+=1
    c['both']+=all(hits)
    c['any']+=any(hits)
counts=collections.Counter()
for d,r,model,ns,src,created,late in a.execute("select date,target_region,ai_model,main_numbers,run_source,created_at,late from predictions where "+period):
 if late or not timely(d,r,created): counts['late']+=1;continue
 if src not in {'auto_daily','ai_chain','fallback'} and (src,r)!=('rerun_post_mt','MB'): counts['other']+=1;continue
 counts[src]+=1
 if not json.loads(ns): counts['empty']+=1;continue
 grade(d,r,model,json.loads(ns),src)
rows=[]
for d,r,b,l,created,raw,st,ls in a.execute("select date,region,bach_thu,lo2,created_at,source_predictions_json,bach_thu_status,lo2_status from final_bundles where status='ACTIVE' and "+period+" order by date,region"):
 if not timely(d,r,created):counts['late_total']+=1;continue
 ns=json.loads(l)
 assert b==ns[0] and (b in tails[d,r])==(st=='WIN'),(d,r,b,ns,st)
 assert all(x in tails[d,r] for x in ns)==(ls=='WIN'),(d,r,ls,ns)
 grade(d,r,'TOTAL',ns,'active')
 if d=='2026-12-17':
  for pos,line in enumerate(json.loads(raw)['score_breakdown'],1):
   num=line['number']
   for x in line['components']:
    rows.append([r,b,pos,num,int(num in tails[d,r]),line['score']]+[x[k] for k in 'model run_source position effective_weight strength_weight verdict_weight lane_weight position_weight score'.split()])

save('B4','region BT rank number hit total model source position weight strength10 verdict lane pos component',rows)
def pct(x,n):return round(100*x/n,2) if n else ''
res=[]
for (g,model,r),c in sorted(stats.items()):
 row=[g,model,r,c['bt'],c['n'],pct(c['bt'],c['n']),c['both'],c['k'],pct(c['both'],c['k']),c['any'],pct(c['any'],c['k'])]
 res.append(row)

save('G3','scope model region BT_hit BT_n BT_pct both_hit pair_n both_pct any_hit any_pct',res)
print(counts)
cols='id name region day_of_week station priority condition_type condition_source condition_operator condition_value suggested_numbers is_active source_region source_day_of_week source_station'
save('E1',cols+' live_bonus',([*row,0] for row in a.execute('select '+cols.replace(' ',',')+' from pattern_rules order by id') if row[11]==0))
bad={'MN':'05-08 05-09 02-24 11-27 05-10 03-15 04-01 02-23 03-25 02-16','MT':'06-16 06-24 04-11 03-20 02-25 03-24 10-06 10-14 11-27 11-13','MB':'05-24 06-02 07-03 05-19 06-29 07-20 07-27 07-28 08-22 04-20'}
picked={('2026-'+d,r):[] for r,x in bad.items() for d in x.split()}
daily=collections.defaultdict(list)
for s in trace.read_text(encoding='utf8').splitlines():
 if not s.strip():continue
 j=json.loads(s)
 d,r=j.get('date') or j.get('target_date'),j.get('region') or j.get('target_region')
 if not d or not r:continue
 ver=(j.get('prompt_layers') or {}).get('prompt_bundle') or j.get('prompt_version') or ''
 sha=j.get('runtime_prompt_sha256') or ''
 if (d,r) in picked:picked[d,r].append([j.get('model'),ver,sha])
 daily[d,r].append((ver,sha))
save('A1','date region model version runtime_prompt_sha256',([d,r,*it] for (d,r),items in sorted(picked.items()) for it in (items or [['NO_TRACE','','']])))
save('A2','date region observed_versions rows with_hash unique_hash',([d,r,' / '.join(sorted(set(x for x,y in z if x))),len(z),sum(bool(y) for x,y in z),len(set(y for x,y in z if y))] for (d,r),z in sorted(daily.items())))
print('TRACE',min(daily),max(daily),sum(bool(z) for z in picked.values()),sum(any(x[2] for x in z) for z in picked.values()),sorted(set(x for (d,r),z in daily.items() if d>='2026-12-03' for x,y in z)))
for month in ['03','09','10','11']:
 r='MT' if month=='03' else 'MB'
 print(month,a.execute("select count(distinct ai_model) from predictions where target_region=? and date like ?",(r,'2026-'+month+'-%')).fetchone(),set(x for (d,k),z in daily.items() if k==r and d[5:7]==month for x,y in z))
for file in ['meta_learner','ml_models']:
 print(file,[ast.literal_eval(q.value) for q in ast.parse(Path('web/backend/'+file+'.py').read_text(encoding='utf8')).body if isinstance(q,ast.Assign) and getattr(q.targets[0],'id','')=='FEATURE_COLS'])
for start,end in [('09-01','09-13'),('09-14','09-30'),('10-01','10-31'),('11-01','11-30')]:
 args=('2026-'+start,'2026-'+end)
 print(start,a.execute("select model_count,count(*) from final_bundles where status='ACTIVE' and region='MB' and date between ? and ? group by 1",args).fetchall())
 print(a.execute("select ai_model,count(*) from predictions where date between ? and ? and target_region='MB' and late=0 and run_source in ('ai_chain','rerun_post_mt') and substr(created_at,12,8)<='17:58:00' group by 1",args).fetchall())
print(a.execute("select run_at,action from ml_retrain_guard_log where action='RETRAINED' and run_at<'2026-07-26'").fetchall())
print(a.execute("select count(*),min(created_at),max(created_at) from training_history where date='2026-12-13'").fetchall())
print(a.execute("select distinct ai_model from predictions where date like '2026-03-%' and target_region='MT' and run_source='auto_daily'").fetchall())
print(a.execute("select setting_key,setting_value from app_settings where setting_key in ('rule_skip_threshold','rule_confirm_threshold','retrain_day','retrain_time') or setting_key like 'rule_min_strength_for_chot%'").fetchall())
print(a.execute("""select count(*),min(n),max(n) from (
select d.date,d.target_region,d.ai_model,count(o.date) n from predictions d left join predictions o
on d.target_region=o.target_region and d.ai_model=o.ai_model and o.date>=date(d.date,'-30 days')
and o.date<d.date and o.status in ('WIN','LOSE','PARTIAL')
where d.date between '2026-10-21' and '2026-12-19' and d.ai_model in ('lstm','random-forest','xgboost','meta-learning')
group by d.date,d.target_region,d.ai_model)""").fetchall())
```

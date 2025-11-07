
import React, {useState, useEffect} from "react";
import axios from "axios";

export default function Settings(){
  const [cfg, setCfg] = useState({interval_minutes:0,destination:'local',s3_bucket:'',s3_prefix:''});
  useEffect(()=>{ load() }, []);
  const load = async ()=>{ try{ const r = await axios.get('/api/backup/config'); setCfg({...cfg,...r.data}); }catch(e){ } }
  const save = async ()=>{ await axios.post('/api/backup/config', cfg); alert('Saved'); }
  const trigger = async ()=>{ await axios.post('/api/backup/trigger'); alert('Backup triggered'); load(); }
  return (<div>
    <h2>الاعدادات</h2>
    <div>
      <label>Interval minutes (0=disabled)</label>
      <input type="number" value={cfg.interval_minutes||0} onChange={e=>setCfg({...cfg, interval_minutes: parseInt(e.target.value||0)})} />
      <br/>
      <label>Destination</label>
      <select value={cfg.destination||'local'} onChange={e=>setCfg({...cfg, destination:e.target.value})}>
        <option value="local">Local</option>
        <option value="s3">S3</option>
      </select>
      <br/>
      <label>S3 Bucket</label>
      <input value={cfg.s3_bucket||''} onChange={e=>setCfg({...cfg, s3_bucket:e.target.value})} />
      <br/>
      <label>S3 Prefix</label>
      <input value={cfg.s3_prefix||''} onChange={e=>setCfg({...cfg, s3_prefix:e.target.value})} />
      <br/>
      <button onClick={save}>حفظ</button>
      <button onClick={trigger}>تشغيل نسخة احتياطية الآن</button>
    </div>
  </div>);
}

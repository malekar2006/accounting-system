
import React, {useState} from "react";
import axios from "axios";

export default function Reports(){
  const [trial, setTrial] = useState(null);
  const [bs, setBs] = useState(null);
  const [is, setIs] = useState(null);
  const loadTrial = async ()=>{ const r = await axios.get('/api/reports/trial-balance'); setTrial(r.data); }
  const loadBs = async ()=>{ const r = await axios.get('/api/reports/balance-sheet'); setBs(r.data); }
  const loadIs = async ()=>{ const r = await axios.get('/api/reports/income-statement'); setIs(r.data); }
  return (<div>
    <h2>التقارير</h2>
    <div>
      <button onClick={loadTrial}>ميزان المراجعة</button>
      <button onClick={()=>{window.open("/api/export/trial-balance/excel","_blank")}}>تصدير Excel</button>
      <button onClick={()=>{window.open("/api/export/trial-balance/pdf","_blank")}}>تصدير PDF</button>
      <button onClick={loadBs}>الميزانية العمومية</button>
      <button onClick={loadIs}>قائمة الدخل</button>
    </div>
    {trial && <pre>{JSON.stringify(trial, null, 2)}</pre>}
    {bs && <pre>{JSON.stringify(bs, null, 2)}</pre>}
    {is && <pre>{JSON.stringify(is, null, 2)}</pre>}
  </div>);
}

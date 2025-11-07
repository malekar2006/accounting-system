
import React, {useState, useEffect} from "react";
import axios from "axios";

export default function Journal(){
  const [accounts, setAccounts] = useState([]);
  const [lines, setLines] = useState([{account_id:'', debit:0, credit:0}]);
  const [desc, setDesc] = useState('');
  const [recent, setRecent] = useState([]);
  useEffect(()=>{ loadAccounts(); loadRecent() }, []);
  const loadAccounts = async ()=>{ const res = await axios.get('/api/accounts/'); setAccounts(res.data); }
  const loadRecent = async ()=>{ const res = await axios.get('/api/journal/recent'); setRecent(res.data.recent); }
  const addLine = ()=> setLines([...lines, {account_id:'', debit:0, credit:0}]);
  const updateLine = (i, key, val)=> { const c = [...lines]; c[i][key] = val; setLines(c); }
  const submit = async ()=>{
    try{
      const payload = {description:desc, lines};
      const res = await axios.post('/api/journal/entries', payload);
      alert('Saved. Journal ID: ' + res.data.id);
      setDesc(''); setLines([{account_id:'',debit:0,credit:0}]);
      loadRecent();
    }catch(e){ alert('Error: ' + (e.response?.data?.detail || e.message)) }
  }
  const post = async (id)=>{ 
    try{
      await axios.post('/api/journal/post/'+id);
      alert('Posted journal ' + id);
      loadRecent();
    }catch(e){ alert('Error: ' + (e.response?.data?.detail || e.message)) }
  }
  return (<div>
    <h2>قيود اليومية</h2>
    <div>
      <input placeholder="البيان" value={desc} onChange={e=>setDesc(e.target.value)} />
      <h4>الأسطر</h4>
      {lines.map((l,i)=>(
        <div key={i}>
          <select value={l.account_id} onChange={e=>updateLine(i,'account_id', parseInt(e.target.value || ''))}>
            <option value=''>اختر حساب</option>
            {accounts.map(a=> <option key={a.id} value={a.id}>{a.code} - {a.name}</option>)}
          </select>
          <input type="number" value={l.debit} onChange={e=>updateLine(i,'debit', parseFloat(e.target.value || 0))} />
          <input type="number" value={l.credit} onChange={e=>updateLine(i,'credit', parseFloat(e.target.value || 0))} />
        </div>
      ))}
      <button onClick={addLine}>اضف سطر</button>
      <button onClick={submit}>احفظ القيد</button>
    </div>

    <h3>القيود الأخيرة</h3>
    <table border="1" cellPadding="6">
      <thead><tr><th>الرقم</th><th>البيان</th><th>التاريخ</th><th>الحالة</th><th>إجراءات</th></tr></thead>
      <tbody>
        {recent.map(r=> (
          <tr key={r.id}>
            <td>{r.id}</td>
            <td>{r.description}</td>
            <td>{new Date(r.date).toLocaleString()}</td>
            <td>{r.posted ? 'منشور' : 'مسودة'}</td>
            <td>
              {!r.posted && <button onClick={()=>post(r.id)}>نشر</button>}
            </td>
          </tr>
        ))}
      </tbody>
    </table>
  </div>);
}

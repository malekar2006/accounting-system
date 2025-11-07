
import React, {useState, useEffect} from "react";
import axios from "axios";

export default function Accounts(){
  const [list, setList] = useState([]);
  const [form, setForm] = useState({code:'', name:'', type:'Asset'});
  useEffect(()=>{ load() }, []);
  const load = async ()=>{ const res = await axios.get('/api/accounts/'); setList(res.data); }
  const submit = async ()=>{ await axios.post('/api/accounts/', form); setForm({code:'',name:'',type:'Asset'}); load(); }
  return (<div>
    <h2>الحسابات</h2>
    <div>
      <input placeholder="Code" value={form.code} onChange={e=>setForm({...form,code:e.target.value})} />
      <input placeholder="Name" value={form.name} onChange={e=>setForm({...form,name:e.target.value})} />
      <select value={form.type} onChange={e=>setForm({...form,type:e.target.value})}>
        <option>Asset</option><option>Liability</option><option>Equity</option><option>Revenue</option><option>Expense</option>
      </select>
      <button onClick={submit}>إنشاء حساب</button>
    </div>
    <h3>قائمة الحسابات</h3>
    <ul>
      {list.map(a=> <li key={a.id}>{a.code} - {a.name} ({a.type})</li>)}
    </ul>
  </div>);
}

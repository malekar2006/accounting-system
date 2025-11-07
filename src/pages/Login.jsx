
import React, {useState} from "react";
import axios from "axios";

export default function Login({onLogin}){
  const [username, setUsername] = useState("");
  const [password, setPassword] = useState("");
  const submit = async ()=>{
    try{
      const res = await axios.post('/api/auth/token', {username, password});
      const token = res.data.access_token;
      localStorage.setItem('token', token);
      axios.defaults.headers.common['Authorization'] = 'Bearer ' + token;
      onLogin();
    }catch(e){
      alert('Login failed: ' + (e.response?.data?.detail || e.message));
    }
  }
  return (<div>
    <h2>تسجيل الدخول</h2>
    <input placeholder="اسم المستخدم" value={username} onChange={e=>setUsername(e.target.value)} />
    <input placeholder="كلمة المرور" type="password" value={password} onChange={e=>setPassword(e.target.value)} />
    <button onClick={submit}>دخول</button>
  </div>);
}

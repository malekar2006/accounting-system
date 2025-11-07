
import React, {useState, useEffect} from "react";
import Accounts from "./pages/Accounts";
import Journal from "./pages/Journal";
import Reports from "./pages/Reports";
import Login from "./pages/Login";
import Settings from "./pages/Settings";
import axios from "axios";

export default function App(){
  const [page, setPage] = useState("home");
  const [token, setToken] = useState(localStorage.getItem('token')||null);
  useEffect(()=>{ if(token){ axios.defaults.headers.common['Authorization'] = 'Bearer ' + token } }, [token]);
  const onLogin = ()=> setToken(localStorage.getItem('token'));
  return (
    <div style={{padding:20,fontFamily:'sans-serif'}}>
      <h1>النظام المحاسبي المتكامل - مساعد ذكي</h1>
      <nav style={{marginBottom:10}}>
        <button onClick={()=>setPage("home")}>الصفحة الرئيسية</button>{" "}
        <button onClick={()=>setPage("accounts")}>الحسابات</button>{" "}
        <button onClick={()=>setPage("journal")}>قيود اليومية</button>{" "}
        <button onClick={()=>setPage("reports")}>التقارير</button>{" "}
        <button onClick={()=>setPage("settings")}>الاعدادات</button>
      </nav>
      {!token && <Login onLogin={onLogin} />}
      {token && <>
        {page==="home" && <div><p>مرحبًا — استخدم القائمة لادارة الحسابات، إضافة قيود يومية، وعرض التقارير.</p></div>}
        {page==="accounts" && <Accounts />}
        {page==="journal" && <Journal />}
        {page==="reports" && <Reports />}
        {page==="settings" && <Settings />}
      </>}
    </div>
  );
}

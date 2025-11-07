\
// SystemOwnerDemo.jsx
// Demo React component (display-only) for System Owner Panel
import React, { useState } from 'react';

export default function SystemOwnerDemo() {
  const initialComponents = [
    { id: 'branches', name: 'الفروع', is_active: true, is_visible: true, parent: null },
    { id: 'bookings', name: 'الحجوزات', is_active: true, is_visible: true, parent: null },
    { id: 'hr', name: 'شؤون الموظفين', is_active: true, is_visible: true, parent: null },
    { id: 'reports', name: 'التقارير', is_active: true, is_visible: true, parent: null },
    { id: 'payments', name: 'المدفوعات', is_active: true, is_visible: true, parent: null }
  ];

  const [components, setComponents] = useState(initialComponents);
  const [auditLogs, setAuditLogs] = useState([]);
  const [codes, setCodes] = useState([]);
  const [ownerUser] = useState({ username: 'malek2025', is_super_owner: true, twofa: true });

  function pushAudit(action, target, before, after, reason = '') {
    const entry = {
      id: Math.random().toString(36).slice(2,9),
      user: ownerUser.username,
      action,
      target,
      before,
      after,
      reason,
      at: new Date().toLocaleString()
    };
    setAuditLogs(prev => [entry, ...prev]);
  }

  function toggleVisibility(id){
    const comp = components.find(c => c.id === id);
    setComponents(prev => prev.map(c => c.id === id ? {...c, is_visible: !c.is_visible} : c));
    pushAudit('toggle_visibility', id, {is_visible: comp?.is_visible}, {is_visible: !comp?.is_visible}, 'تعديل من لوحة المالك');
  }

  function toggleActive(id){
    const comp = components.find(c => c.id === id);
    setComponents(prev => prev.map(c => c.id === id ? {...c, is_active: !c.is_active} : c));
    pushAudit('toggle_active', id, {is_active: comp?.is_active}, {is_active: !comp?.is_active}, 'تعديل من لوحة المالك');
  }

  function generateCodes(plan='monthly', qty=1, duration_days=30){
    const newCodes = Array.from({length: qty}).map(()=> {
      const code = Math.random().toString(36).slice(2,10).toUpperCase();
      return { code, plan, duration_days, issued_at: new Date().toLocaleString(), expires_at: new Date(Date.now()+duration_days*24*3600*1000).toLocaleString(), used: false };
    });
    setCodes(prev => [...newCodes, ...prev]);
    pushAudit('generate_codes', 'subscription_codes', null, {qty, plan, duration_days}, 'توليد أكواد من المالك');
  }

  function revokeCode(code){
    setCodes(prev => prev.map(c => c.code === code ? {...c, revoked: true} : c));
    pushAudit('revoke_code', code, null, {revoked: true}, 'إبطال رمز');
  }

  return (
    <div style={{fontFamily: 'sans-serif', padding: 20, background: '#f6f7fb', minHeight: '100vh'}}>
      <div style={{maxWidth: 1100, margin: '0 auto', background: '#fff', padding: 20, borderRadius: 8}}>
        <header style={{display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 16}}>
          <h1 style={{fontSize: 22}}>لوحة مالك النظام — نسخة عرضية</h1>
          <div style={{textAlign: 'right'}}>
            <div><strong>المستخدم:</strong> {ownerUser.username}</div>
            <div><strong>2FA:</strong> {ownerUser.twofa ? 'مفعل' : 'غير مفعل'}</div>
          </div>
        </header>

        <section style={{display: 'grid', gridTemplateColumns: '2fr 1fr', gap: 20}}>
          <div>
            <h2 style={{marginBottom: 6}}>مكونات النظام</h2>
            <p style={{color: '#666', marginTop: 0}}>يمكن للمالك إظهار/إخفاء وتفعيل/تجميد أي مكون</p>

            <div>
              {components.map(c => (
                <div key={c.id} style={{display: 'flex', justifyContent: 'space-between', alignItems: 'center', padding: 12, border: '1px solid #eee', borderRadius: 6, marginBottom: 8}}>
                  <div>
                    <div style={{fontWeight: 600}}>{c.name}</div>
                    <div style={{fontSize: 12, color: '#888'}}>المعرف: {c.id}</div>
                  </div>
                  <div style={{display: 'flex', gap: 8}}>
                    <button onClick={() => toggleVisibility(c.id)} style={{padding: '6px 10px'}}> {c.is_visible ? 'اخفاء' : 'اظهار'} </button>
                    <button onClick={() => toggleActive(c.id)} style={{padding: '6px 10px'}}> {c.is_active ? 'تجميد' : 'تفعيل'} </button>
                  </div>
                </div>
              ))}
            </div>

            <div style={{marginTop: 14, padding: 12, border: '1px solid #eee', borderRadius: 6}}>
              <h3 style={{margin: 0}}>نظام الاشتراك — توليد أكواد</h3>
              <div style={{marginTop: 10, display: 'flex', gap: 8}}>
                <button onClick={() => generateCodes('monthly', 3, 30)} style={{padding: '8px 12px'}}>توليد 3 أكواد شهرية (30 يوم)</button>
                <button onClick={() => generateCodes('yearly', 2, 365)} style={{padding: '8px 12px'}}>توليد 2 كود سنوي (365 يوم)</button>
              </div>

              <div style={{marginTop: 12}}>
                <h4 style={{marginBottom: 8}}>الأكواد المولدة</h4>
                {codes.length === 0 && <div style={{color: '#666'}}>لا توجد أكواد بعد.</div>}
                {codes.map(c => (
                  <div key={c.code} style={{display: 'flex', justifyContent: 'space-between', alignItems: 'center', padding: 8, border: '1px solid #f0f0f0', borderRadius: 6, marginBottom: 6}}>
                    <div>
                      <div style={{fontFamily: 'monospace'}}>{c.code}</div>
                      <div style={{fontSize: 12, color: '#777'}}>الخطة: {c.plan} • ينتهي: {c.expires_at}</div>
                    </div>
                    <div>
                      <button onClick={() => revokeCode(c.code)} style={{padding: '6px 10px'}}>إبطال</button>
                    </div>
                  </div>
                ))}
              </div>
            </div>

          </div>

          <aside style={{padding: 12, border: '1px solid #eee', borderRadius: 6}}>
            <h3>سجل النشاط (Audit Trail)</h3>
            <div style={{maxHeight: 360, overflow: 'auto', marginTop: 8}}>
              {auditLogs.length === 0 && <div style={{color: '#666'}}>لم يتم تسجيل أي عملية بعد.</div>}
              {auditLogs.map(l => (
                <div key={l.id} style={{padding: 8, borderBottom: '1px solid #fafafa'}}>
                  <div style={{fontSize: 12, color: '#999'}}>{l.at} — {l.user}</div>
                  <div style={{fontWeight: 600}}>{l.action} — {l.target}</div>
                  <div style={{fontSize: 13}}>السبب: {l.reason || '—'}</div>
                </div>
              ))}
            </div>

            <div style={{marginTop: 12}}>
              <h4>ملاحظات أمنية</h4>
              <ul style={{color: '#666', paddingLeft: 18}}>
                <li>هذا العرض تجريبي ولا يتصل بقاعدة بيانات حقيقية.</li>
                <li>لحفظ التغييرات الحقيقية: يجب تشغيل API محمي وعمليات تحقق 2FA قبل التغييرات الحرجة.</li>
              </ul>
            </div>
          </aside>
        </section>

        <footer style={{marginTop: 18, color: '#666'}}>نُسخة عرضية تُظهر سلوك System Owner Panel — لتهيئة النسخة الحقيقية، استخدم السكربتات في المشروع.</footer>
      </div>
    </div>
  );
}

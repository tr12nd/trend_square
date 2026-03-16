import streamlit as st
import uuid
from datetime import datetime, timedelta

st.set_page_config(page_title="Trend Square - Admin", page_icon="🔐")

st.title("🔑 لوحة تحكم الرئيس")
st.write("استخدم هذه اللوحة لتوليد الأكواد التي ستبيعها للتجار.")

admin_pass = st.text_input("كلمة مرور الإدارة", type="password")

if admin_pass == "BOSS-2024":
    st.success("أهلاً بك يا رئيس.. النظام جاهز")
    
    st.divider()
    plan = st.radio("نوع الاشتراك:", ["شهري (30 يوم)", "سنوي (365 يوم)"])
    customer_name = st.text_input("اسم التاجر (للسجلات):")
    
    if st.button("توليد كود تفعيل فريد"):
        # إنشاء كود فريد
        new_key = f"TS-{str(uuid.uuid4()).upper()[:8]}"
        # تحديد تاريخ الانتهاء
        days = 30 if "شهري" in plan else 365
        expiry = (datetime.now() + timedelta(days=days)).strftime("%Y-%m-%d")
        
        st.subheader("✅ الكود الجاهز للبيع:")
        st.code(new_key)
        st.info(f"📅 ينتهي في: {expiry} | 👤 التاجر: {customer_name}")
        
        # التعديل الهام: حفظ الكود بدون مسافات زائدة لضمان القراءة الصحيحة في app.py
        with open("valid_keys.txt", "a", encoding="utf-8") as f:
            f.write(f"{new_key},{expiry}\n")
            
        st.toast(f"تم تسجيل كود {customer_name} بنجاح")

    # ميزة إضافية لك: عرض الأكواد التي بعتها سابقاً
    if st.checkbox("عرض سجل الأكواد المباعة"):
        try:
            with open("valid_keys.txt", "r", encoding="utf-8") as f:
                st.text(f.read())
        except FileNotFoundError:
            st.write("لا توجد أكواد مباعة بعد.")
else:
    if admin_pass != "":
        st.error("كلمة المرور غير صحيحة")
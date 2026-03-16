import streamlit as st
from groq import Groq
import os
from dotenv import load_dotenv
from datetime import datetime
import pandas as pd
import numpy as np

# 1. إعدادات البيئة
load_dotenv()
api_key_env = os.getenv("GROQ_API_KEY")
st.set_page_config(page_title="Trend Square Pro | منصة التاجر الذكي", page_icon="💎", layout="wide")

# 2. دالة التحقق من الكود (الجسر بين الملفين)
def check_key_from_file(user_key):
    try:
        with open("valid_keys.txt", "r", encoding="utf-8") as f:
            for line in f:
                parts = line.strip().split(',')
                if len(parts) == 2:
                    stored_key, expiry = parts
                    if user_key.strip() == stored_key.strip():
                        if datetime.now() <= datetime.strptime(expiry, "%Y-%m-%d"):
                            return True
        return False
    except FileNotFoundError:
        return False
    except Exception:
        return False

# 3. إدارة حالة الجلسة
if 'is_pro' not in st.session_state:
    st.session_state['is_pro'] = False

# بيانات الأسواق الاحترافية
MARKETS = {
    "العراق": {"rate": 1530, "symbol": "د.ع", "ad": "TikTok", "cpc": "0.05 - 0.15", "cities": ["بغداد", "البصرة", "أربيل", "الموصل"]},
    "السعودية": {"rate": 3.75, "symbol": "ر.س", "ad": "Snapchat", "cpc": "0.20 - 0.45", "cities": ["الرياض", "جدة", "الدمام", "مكة"]},
    "مصر": {"rate": 48.50, "symbol": "ج.م", "ad": "Facebook", "cpc": "0.03 - 0.10", "cities": ["القاهرة", "الإسكندرية", "المنصورة", "الجيزة"]},
    "الخليج": {"rate": 3.67, "symbol": "د.إ", "ad": "Instagram", "cpc": "0.30 - 0.60", "cities": ["دبي", "أبوظبي", "الشارقة"]}
}

# رادار المنتجات الرابحة اليوم
WINNING_PRODUCTS = [
    "ماكينة قهوة محمولة 🔥",
    "منظم أحذية ذكي 🔥",
    "إضاءة ليد ذكية 🔥",
    "مصحح وضعية الظهر 🔥",
    "خلاط رياضي لاسلكي 🔥"
]

st.markdown("<h1 style='text-align:center;'>TREND SQUARE PRO 🚀</h1>", unsafe_allow_html=True)

# 4. القائمة الجانبية (Sidebar) المحدثة
with st.sidebar:
    st.image("https://cdn-icons-png.flaticon.com/512/2539/2539611.png", width=100)
    
    if not st.session_state['is_pro']:
        st.subheader("🔓 تفعيل العضوية")
        user_key_input = st.text_input("أدخل كود الاشتراك", type="password")
        if st.button("تفعيل الميزات الاحترافية"):
            if check_key_from_file(user_key_input):
                st.session_state['is_pro'] = True
                st.success("✅ تم التفعيل بنجاح!")
                st.rerun()
            else:
                st.error("❌ الكود غير صحيح أو منتهي")
        
        # --- إضافة زر التليجرام للمستخدمين غير المشتركين ---
        st.divider()
        st.subheader("💎 ترقية الحساب")
        st.write("احصل على ميزات المحترفين، رادار المنتجات، والتقارير الاستراتيجية.")
        
        # رابط بوت تليجرام الخاص بك من واقع الصورة
        telegram_bot_url = "https://t.me/TrendSquarebot" 
        
        st.link_button("🚀 اشترك الآن عبر تليجرام", telegram_bot_url, use_container_width=True)
        st.info("💡 بعد الدفع، ستحصل على كود التفعيل لإدخاله أعلاه.")
        # --------------------------------------------------

    else:
        st.success("⭐ حساب احترافي نشط")
        if st.button("تسجيل الخروج"):
            st.session_state['is_pro'] = False
            st.rerun()
    
    st.divider()
    # ميزة: رادار المنتجات الرابحة (تظهر فقط للمحترفين)
    if st.session_state['is_pro']:
        st.subheader("🔥 رادار المنتجات الرابحة اليوم")
        for i, prod in enumerate(WINNING_PRODUCTS, 1):
            st.write(f"{i}. {prod}")
    else:
        st.info("🔒 اشترك لمشاهدة رادار المنتجات الرابحة يومياً.")

# 5. واجهة المدخلات الرئيسية
selected_market = st.selectbox("📍 اختر السوق المستهدف", list(MARKETS.keys()))
col1, col2 = st.columns(2)
with col1:
    p_name = st.text_input("📦 اسم المنتج")
    cost = st.number_input("💵 التكلفة الإجمالية بالدولار ($)", min_value=0.0)
with col2:
    s_price = st.number_input("💰 سعر البيع المستهدف بالدولار ($)", min_value=0.0)
    ads = st.number_input("📢 ميزانية الإعلان لكل قطعة ($)", min_value=0.0)

# 6. المعالجة والنتائج المتقدمة
if st.button("🚀 ابدأ تحليل الجدوى العميق", type="primary"):
    if p_name and s_price > 0:
        profit_usd = s_price - (cost + ads)
        profit_local = profit_usd * MARKETS[selected_market]['rate']
        margin = (profit_usd / s_price * 100) if s_price > 0 else 0
        
        st.divider()
        res1, res2, res3 = st.columns(3)
        res1.metric("الربح الصافي المتوقع", f"{profit_local:,.0f} {MARKETS[selected_market]['symbol']}")
        res2.metric("هامش الربح", f"{margin:.1f}%")
        res3.metric("المنصة الأفضل لهذا السوق", MARKETS[selected_market]['ad'])
        # --- منطقة ميزات المحترفين (Pro Insights) ---
        if st.session_state['is_pro']:
            st.markdown("---")
            st.subheader("💎 تحليلات التاجر المحترف (Pro Insights)")
            
            c1, c2 = st.columns(2)
            with c1:
                # ميزة: مؤشر الجدوى الإقليمية
                st.markdown(f"📊 مؤشر الطلب في مدن {selected_market}")
                chart_data = pd.DataFrame({
                    'المدينة': MARKETS[selected_market]['cities'],
                    'قوة الطلب %': np.random.randint(65, 98, size=4) # محاكاة لبيانات الطلب
                })
                st.bar_chart(chart_data.set_index('المدينة'))
            
            with c2:
                # ميزة: حاسبة الإعلانات الدقيقة
                st.markdown("🎯 بيانات الإعلانات الدقيقة")
                st.info(f"في {selected_market}: تكلفة النقرة (CPC) المتوقعة هي {MARKETS[selected_market]['cpc']} $")
                st.warning("💡 نصيحة احترافية: قم باستهداف الجمهور المهتم بـ 'التسوق أونلاين' لرفع التحويل.")

            st.divider()
            
            # ميزة: التقرير الاستراتيجي الشامل (AI)
            with st.spinner("🤖 يتم الآن توليد التقرير الاستراتيجي عبر الذكاء الاصطناعي..."):
                try:
                    client = Groq(api_key=api_key_env)
                    full_prompt = f"""
                    أنت خبير تجارة إلكترونية في الشرق الأوسط. حلل منتج ({p_name}) في سوق ({selected_market}):
                    1. تحليل المنافسين: ما هي نقاط الضعف الشائعة لهذا النوع من المنتجات؟
                    2. توصية الموردين: قارن بين الاستيراد من الصين والبحث عن مورد محلي لهذا المنتج.
                    3. توقعات الطلب الموسمية: متى يبلغ الطلب ذروته؟
                    4. خطة تسويقية سريعة: أعطني 3 نصائح إعلانية لزيادة مبيعات هذا المنتج فوراً.
                    """
                    completion = client.chat.completions.create(
                        model="llama-3.3-70b-versatile",
                        messages=[{"role": "user", "content": full_prompt}]
                    )
                    st.markdown("### 📝 التقرير الاستراتيجي الشامل")
                    st.markdown(completion.choices[0].message.content) # عرض النص كتقرير منظم مثل صورة ff8d2974
                except Exception as e:
                    st.error(f"⚠️ تعذر الاتصال بالمستشار الآلي حالياً.")
        else:
            # رسالة تسويقية لاشتراك Pro
            st.warning("🔒 التقرير الاستراتيجي، رادار المنتجات، وتحليل المدن ميزات متاحة للمحترفين فقط.")
            st.info("💡 التاجر الذكي يستثمر في المعلومات قبل أن يخسر في الإعلانات. فعل اشتراكك الآن!")
import streamlit as st

st.set_page_config(page_title="Least Connections LB", page_icon="⚖️")
st.title("⚖️ Least Connections Load Balancer")
st.markdown("يتم توجيه الطلبات تلقائياً إلى السيرفر الذي يمتلك أقل عدد من الاتصالات النشطة حالياً.")

# 1. إعداد حالة السيرفرات (عدد الاتصالات النشطة)
if 'connections' not in st.session_state:
    st.session_state.connections = {"Server 1": 0, "Server 2": 0, "Server 3": 0}
    st.session_state.logs = []

# 2. زر إرسال الطلب مع منطق التوزيع الذكي
if st.button("🚀 إرسال طلب جديد"):
    # نختار السيرفر صاحب أقل عدد اتصالات
    target = min(st.session_state.connections, key=st.session_state.connections.get)
    st.session_state.connections[target] += 1
    st.session_state.logs.append(f"تم توجيه الطلب إلى: {target}")

# 3. زر لمحاكاة انتهاء الطلبات (لتقليل الحمل)
if st.button("✅ محاكاة انتهاء طلب (تقليل حمل)"):
    # نقلل الحمل عن السيرفر الأكثر انشغالاً
    target = max(st.session_state.connections, key=st.session_state.connections.get)
    if st.session_state.connections[target] > 0:
        st.session_state.connections[target] -= 1
        st.session_state.logs.append(f"انتهت مهمة في: {target}")

# 4. عرض النتائج (Dashboard)
col1, col2, col3 = st.columns(3)
metrics = [col1, col2, col3]
for i, (server, count) in enumerate(st.session_state.connections.items()):
    metrics[i].metric(label=server, value=count, delta="اتصالات نشطة")

st.subheader("سجل العمليات (Logs):")
for log in reversed(st.session_state.logs):
    st.write(log)
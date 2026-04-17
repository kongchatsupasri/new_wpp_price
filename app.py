#%%
import streamlit as st
#%%

# 1. Page Configuration
st.set_page_config(page_title="Profit Tracker", page_icon="💰", layout = 'wide')

st.title("🚀 Sales Profit Calculator")



# 2. Sidebar or Main Inputs
st.sidebar.header("Product Details")
cost_price = 27.98
with st.sidebar:
    st.write(f'ต้นทุน = {cost_price}')

# 3. Main Input for Sell Price
col1, col2, col3 = st.columns([10, 0.5, 10])

with col1: 
    st.subheader("ราคาขายชิ้นแยก")
    sell_price = st.number_input("ใส่ราคาขาย", min_value=0, value=69, step=1)

    shopee_fee = sell_price * 0.22
    tiktok_fee = sell_price * 0.3
    vat = sell_price * 0.07
    profit_shopee = sell_price - (shopee_fee) - (vat) - cost_price
    profit_tiktok = sell_price - (tiktok_fee) - (vat) - cost_price
    pct_profit_shoppee = profit_shopee / cost_price
    pct_profit_tiktok = profit_tiktok / cost_price

    discount_sell_price = sell_price * 0.8
    discount_shopee_fee = discount_sell_price * 0.22
    discount_tiktok_fee = discount_sell_price * 0.3
    discount_vat = discount_sell_price * 0.07
    discount_profit_shopee = discount_sell_price - discount_shopee_fee - discount_vat - cost_price
    discount_profit_tiktok = discount_sell_price - discount_tiktok_fee - discount_vat - cost_price
    discount_pct_profit_shopee = discount_profit_shopee / cost_price
    discount_pct_profit_tiktok = discount_profit_tiktok / cost_price

    col11, col12, col13 = st.columns([10, 0.5, 10])
    with col11:
        st.subheader('shopee (22% fee)')
        st.metric(label="profit", value=f"${profit_shopee:,.2f}")
        st.metric(label="%profit", value=f"{pct_profit_shoppee*100:,.2f}%")

        st.divider()

        st.subheader(f'ถ้าตั้งส่วนลด 20%')
        st.subheader(f'ราคาขายเหลือ {discount_sell_price:,.2f}')
        st.metric(label="profit", value=f"${discount_profit_shopee:,.2f}")
        st.metric(label="%profit", value=f"{discount_pct_profit_shopee*100:,.2f}%")


    with col13:
        st.subheader('tiktok (30% fee)')
        st.metric(label="profit", value=f"${profit_tiktok:,.2f}")
        st.metric(label="%profit", value=f"{pct_profit_tiktok*100:,.2f}%")

        st.divider()
        st.subheader(f'ถ้าตั้งส่วนลด 20%')
        st.subheader(f'ราคาขายเหลือ {discount_sell_price:,.2f}')
        st.metric(label="profit", value=f"${discount_profit_tiktok:,.2f}")
        st.metric(label="%profit", value=f"{discount_pct_profit_tiktok*100:,.2f}%")



with col3: 
    st.subheader("ราคาขาย set 10")
    set_discount = st.number_input("แก้เลขได้เลย ใส่ราคาขาย (ลดจากแผ่นแยกกี่ %)", min_value=0.0, value=3.0, step=1.0)

    set_price = st.number_input(f'ถ้าลด {set_discount}% ราคาเหลือ (แต่แก้เลขได้)', min_value=0.0, value = sell_price*10*(1-set_discount/100))

    set_shopee_fee = set_price * 0.22
    set_tiktok_fee = set_price * 0.3
    set_vat = set_price * 0.07
    set_profit_shopee = set_price - (set_shopee_fee) - (set_vat) - (cost_price*10)
    set_profit_tiktok = set_price - (set_tiktok_fee) - (set_vat) - (cost_price * 10)
    set_pct_profit_shoppee = set_profit_shopee / (cost_price*10)
    set_pct_profit_tiktok = set_profit_tiktok / (cost_price*10)

    set_discount_sell_price = set_price * 0.8
    set_discount_shopee_fee = set_discount_sell_price * 0.22
    set_discount_tiktok_fee = set_discount_sell_price * 0.3
    set_discount_vat = set_discount_sell_price * 0.07
    set_discount_profit_shopee = set_discount_sell_price - set_discount_shopee_fee - set_discount_vat - (cost_price*10)
    set_discount_profit_tiktok = set_discount_sell_price - set_discount_tiktok_fee - set_discount_vat - (cost_price*10)
    set_discount_pct_profit_shopee = set_discount_profit_shopee / (cost_price*10)
    set_discount_pct_profit_tiktok = set_discount_profit_tiktok / (cost_price*10)


    col21, col22, col23 = st.columns([10, 0.5, 10])
    with col21:
        st.subheader('shopee (22% fee)')
        st.metric(label="profit", value=f"${set_profit_shopee:,.2f}")
        st.metric(label="%profit", value=f"{set_pct_profit_shoppee*100:,.2f}%")

        st.divider()

        st.subheader(f'ถ้าตั้งส่วนลด 20%')
        st.subheader(f'ราคาขายเหลือ {set_discount_sell_price:,.2f}')
        st.metric(label="profit", value=f"${set_discount_profit_shopee:,.2f}")
        st.metric(label="%profit", value=f"{set_discount_pct_profit_shopee*100:,.2f}%")


    with col23:
        st.subheader('tiktok (30% fee)')
        st.metric(label="profit", value=f"${set_profit_tiktok:,.2f}")
        st.metric(label="%profit", value=f"{set_pct_profit_tiktok*100:,.2f}%")

        st.divider()
        st.subheader(f'ถ้าตั้งส่วนลด 20%')
        st.subheader(f'ราคาขายเหลือ {set_discount_sell_price:,.2f}')
        st.metric(label="profit", value=f"${set_discount_profit_tiktok:,.2f}")
        st.metric(label="%profit", value=f"{set_discount_pct_profit_tiktok*100:,.2f}%")
# %%

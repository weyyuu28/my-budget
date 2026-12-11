import streamlit as st
import database
import pandas as pd
import plotly.express as px
from streamlit_option_menu import option_menu

database.init_db()

st.set_page_config(
    page_title="MyBudget 記帳",
    page_icon="💰",
    layout="wide",
    initial_sidebar_state="expanded"
)
with st.sidebar:
    st.title("記帳系統")
    st.caption("系統管理")

    page=option_menu(
        "功能選單",
        options=["消費總覽","新增消費","刪除紀錄","修改紀錄","紀錄管理","消費分析"]
    )

    

if page == "消費總覽":
    st.title("消費總覽")
    result = database.get_expenses()
    expenses = []
    
    for id, name, amount, category in result:
        expense = {
            "編號": id,
            "名稱": name,
            "價格": amount,
            "分類": category
        }
    
        expenses.append(expense)

    df = pd.DataFrame(
            expenses,
            columns=["編號", "名稱", "價格", "分類"]
        )

    col1, col2, col3, col4 = st.columns(4)

    if not df.empty:
        col1.metric("總消費金額", f"{df['價格'].sum():,.0f} 元")
        col2.metric("總消費筆數", f"{len(df)} 筆")
        col3.metric("平均消費金額", f"{df['價格'].mean():.2f} 元")
        col4.metric("最高單筆消費", f"{df['價格'].max():,.0f} 元")
    else:
        col1.metric("總消費金額", "0 元")
        col2.metric("總消費筆數", "0 筆")
        col3.metric("平均消費金額", "0 元")
        col4.metric("最高單筆消費", "0 元")

    st.subheader("各分類消費分析")

    if not df.empty:
        result = df.groupby("分類")["價格"].sum()
        average = df.groupby("分類")["價格"].mean()

        analysis = pd.DataFrame({
            "總金額": result,
            "平均金額": average,
            "消費占比": result / result.sum() * 100
        })

        analysis = analysis.sort_values("總金額", ascending=False)

        analysis = analysis.round(2)

        st.dataframe(analysis)

    else:
        st.info("目前沒有消費紀錄")


elif page == "新增消費":
    st.title("新增消費")

    name = st.text_input("消費名稱")
    
    amount = st.number_input("消費金額", min_value=0.0)
    
    category = st.selectbox(
        "消費分類",
        ["飲食", "交通", "購物", "娛樂", "教育", "醫療", "其他"],
        key="add_category"
    )
    
    if st.button("新增消費"):
    
        if name.strip()=="" or amount <=0:
            st.error("請輸入正確的消費資料！")
        else:
            database.add_expenses(name,amount,category)
            st.success("新增成功！")

    st.subheader("消費紀錄")

    result = database.get_expenses()
    expenses = []

    for id, name, amount, category in result:
        expense = {
            "編號": id,
            "名稱": name,
            "價格": amount,
            "分類": category
        }

        expenses.append(expense)

    df = pd.DataFrame(
        expenses,
        columns=["編號", "名稱", "價格", "分類"]
    )


    st.dataframe(df, hide_index=True)

elif page == "刪除紀錄":
    st.title("刪除紀錄")
    delete_id=st.number_input("輸入編號:",min_value=1,step=1)
    if st.button("刪除"):
        database.delete_expenses(delete_id)
        st.success("刪除成功！")

    st.subheader("消費紀錄")
    
    result = database.get_expenses()
    expenses = []
    
    for id, name, amount, category in result:
        expense = {
            "編號": id,
            "名稱": name,
            "價格": amount,
            "分類": category
        }
    
        expenses.append(expense)
    
    df = pd.DataFrame(
        expenses,
        columns=["編號", "名稱", "價格", "分類"]
    )
    
    
    st.dataframe(df, hide_index=True)

elif page == "修改紀錄":
    st.title("修改紀錄")
    update_id = st.number_input("輸入要修改的編號:",min_value=1,step=1)
    update_name = st.text_input("新的消費名稱")
    update_amount = st.number_input("新的消費價格",min_value=0.0)
    update_category = st.selectbox(
        "消費分類",
        ["飲食", "交通", "購物", "娛樂", "教育", "醫療", "其他"],
        key="update_category"
    )

    if st.button("修改紀錄"):
        if update_name.strip()=="" or update_amount <=0:
            st.error("請輸入正確的消費資料！")
        else:
            database.update_expenses(update_id,update_name,update_amount,update_category)
            st.success("修改成功")

    st.subheader("消費紀錄")

    result = database.get_expenses()
    expenses = []

    for id, name, amount, category in result:
        expense = {
            "編號": id,
            "名稱": name,
            "價格": amount,
            "分類": category
        }

        expenses.append(expense)

    df = pd.DataFrame(
        expenses,
        columns=["編號", "名稱", "價格", "分類"]
    )


    st.dataframe(df, hide_index=True)


elif page == "紀錄管理":
    st.title("紀錄管理")
    result = database.get_expenses()
    expenses = []
    
    for id, name, amount, category in result:
        expense = {
            "編號": id,
            "名稱": name,
            "價格": amount,
            "分類": category
        }
    
        expenses.append(expense)
    
    df = pd.DataFrame(
        expenses,
        columns=["編號", "名稱", "價格", "分類"]
    )


    selected = st.selectbox(
        "選擇要查看的分類",
        ["全部", "飲食", "交通", "購物", "娛樂", "教育", "醫療", "其他"],
        key="filter_category"
    )

    min_amount = st.number_input(
        "最低消費金額",
        min_value=0.0
    )

    if selected == "全部":
        result = df[df["價格"]>= min_amount]
    else:
        result = df[(df["分類"] == selected) & (df["價格"] >= min_amount)] 
    st.dataframe(result, hide_index=True)

elif page == "消費分析":
    st.title("消費分析")
    st.subheader("各分類消費分析")
    result = database.get_expenses()
    expenses = []
    
    for id, name, amount, category in result:
        expense = {
            "編號": id,
            "名稱": name,
            "價格": amount,
            "分類": category
        }
    
        expenses.append(expense)
    
    df = pd.DataFrame(
        expenses,
        columns=["編號", "名稱", "價格", "分類"]
    )
        

    if not df.empty:
        result = df.groupby("分類")["價格"].sum()
        average = df.groupby("分類")["價格"].mean()

        analysis = pd.DataFrame({
            "總金額": result,
            "平均金額": average,
            "消費占比": result / result.sum() * 100
        })

        analysis = analysis.sort_values("總金額", ascending=False)

        analysis = analysis.round(2)

        st.dataframe(analysis)

    else:
        st.info("目前沒有消費紀錄")

    st.subheader("消費圖表分析")

    if not df.empty:
        result = df.groupby("分類")["價格"].sum().reset_index()
    
        result = result.sort_values("價格", ascending=False)

        fig1 = px.pie(
            df,
            names="分類",
            values="價格",
            title="各分類消費占比",
            hole=0.4
        )


        fig2 = px.bar(
            result,
            x="分類",
            y="價格",
            title="各分類消費金額",
            color="分類",
            text_auto=True
        )


        col1,col2=st.columns(2)
        col1.plotly_chart(fig1)
        col2.plotly_chart(fig2)

        result = df.groupby("分類")["價格"].mean().reset_index()
    
        result = result.sort_values("價格", ascending=False)

        result = result.round(2)

        fig3 = px.bar(
            result,
            x="分類",
            y="價格",
            title="各分類平均消費金額",
            color="分類",
            text_auto=True
        )
        st.plotly_chart(fig3)

    else:
        st.info("沒有紀錄，無法產生圖表")



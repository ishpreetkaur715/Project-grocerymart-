import datetime
import random
import string
from datetime import date, timedelta

from flask import request, render_template, session, redirect, url_for

from base import app
from base.com.controller.load_controller import user_load_controller, user_update_order_status
from base.com.controller.login_controller import admin_login_session, admin_logout_session
from base.com.dao.cart_dao import CartDAO
from base.com.dao.login_dao import LoginDAO
from base.com.dao.order_dao import OrderDAO
from base.com.vo.cart_vo import CartVO
from base.com.vo.login_vo import LoginVO
from base.com.vo.order_vo import OrderVO


@app.route('/user/insert_order')
def user_insert_order():
    try:
        if admin_login_session() == "user":

            order_number = ''.join((random.choice(string.digits)) for x in range(7))
            order_datetime = datetime.datetime.now()
            today_date = date.today()
            next_day = timedelta(1)
            order_shipped_date = today_date + next_day
            order_status = 'Awaiting Delivery'
            order_billing_id = session['session_billing_id']
            order_price = request.args.get('order_price')
            login_vo = LoginVO()
            login_dao = LoginDAO()
            order_vo = OrderVO()
            order_dao = OrderDAO()
            cart_vo = CartVO()
            cart_dao = CartDAO()

            login_vo.login_username = request.cookies.get('login_username')
            login_id = login_dao.find_login_id(login_vo)
            cart_vo.cart_login_id = login_id
            cart_vo.cart_status = "Pending"
            cart_vo_list = cart_dao.get_cart(cart_vo)
            cart_dict_list = [index.as_dict() for index in cart_vo_list]
            order_cart_id = ""
            for row in cart_dict_list:
                order_cart_id += str(row['cart_id']) + ","

            order_vo.order_login_id = login_id
            order_vo.order_billing_id = order_billing_id
            order_vo.order_number = order_number
            order_vo.order_datetime = order_datetime
            order_vo.order_shipped_date = order_shipped_date
            order_vo.order_status = order_status
            order_vo.order_price = order_price
            order_vo.order_cart_id = order_cart_id
            order_dao.insert_order(order_vo)
            return redirect(url_for('user_view_order'))
        else:
            return admin_logout_session()
    except Exception as ex:
        print("insert_order route exception occured>>>>>>>>", ex)


@app.route('/user/view_order')
def user_view_order():
    try:
        if admin_login_session() == "user":
            category_list, subcategory_list, category_vo_list = user_load_controller()
            user_update_order_status()
            login_vo = LoginVO()
            login_dao = LoginDAO()
            order_vo = OrderVO()
            order_dao = OrderDAO()

            login_vo.login_username = request.cookies.get('login_username')
            login_id = login_dao.find_login_id(login_vo)
            order_vo.order_login_id = login_id
            order_vo.order_status = 'Awaiting Delivery'
            order_vo_list = order_dao.view_order(order_vo)
            return render_template('user/myOrder.html', order_vo_list=order_vo_list, category_list=category_list,
                                   subcategory_list=subcategory_list, category_vo_list=category_vo_list)
        else:
            return admin_logout_session()

    except Exception as ex:
        print("view_order route exception occured>>>>>>>>", ex)


@app.route('/user/checkout')
def user_checkout():
    try:
        if admin_login_session() == "user":

            cart_dao = CartDAO()
            login_vo = LoginVO()
            login_dao = LoginDAO()
            order_vo = OrderVO()
            order_dao = OrderDAO()
            order_id = request.args.get('orderId')
            login_vo.login_username = request.cookies.get('login_username')
            login_id = login_dao.find_login_id(login_vo)
            order_vo.order_login_id = login_id
            order_vo.order_id = order_id
            order_cart_id_list = order_dao.get_order(order_vo)
            if len(order_cart_id_list) > 0:
                for cart_id in order_cart_id_list:
                    cart_vo = CartVO()
                    cart_vo.cart_id = cart_id
                    cart_vo.cart_status = "Completed"
                    cart_dao.update_cart(cart_vo)
            return render_template("user/checkout.html")

        else:
            return admin_logout_session()
    except Exception as ex:
        print("checkout route exception occured>>>>>>>>", ex)



@app.route('/user/view_all_orders')
def user_view_all_orders():
    try:
        if admin_login_session() == "user":
            category_list, subcategory_list, category_vo_list = user_load_controller()
            login_vo = LoginVO()
            login_dao = LoginDAO()
            order_vo = OrderVO()
            order_dao = OrderDAO()
            login_vo.login_username = request.cookies.get('login_username')
            login_id = login_dao.find_login_id(login_vo)
            order_vo.order_login_id = login_id
            order_vo_list = order_dao.view_past_order(order_vo)
            return render_template("user/allOrders.html",order_vo_list=order_vo_list,category_list=category_list,category_vo_list=category_vo_list,subcategory_list=subcategory_list)
        else:
            return admin_logout_session()
    except Exception as ex:
        print("view_all_orders route exception occured>>>>>>>>", ex)




@app.route('/admin/load_order_details')
def admin_view_order():
    try:
        if admin_login_session() == "admin":
            order_dao = OrderDAO()
            order_vo_list = order_dao.admin_view_order()
            return render_template('admin/viewOrder.html', order_vo_list=order_vo_list)
        else:
            return admin_logout_session()

    except Exception as ex:
        print(" admin_view_order route exception occured>>>>>>>>", ex)



@app.route('/admin/load_bill_details')
def admin_bill_details():
    try:
        if admin_login_session() == "admin":
            order_vo = OrderVO()
            order_dao = OrderDAO()
            order_id = request.args.get('orderId')
            order_vo.order_id = order_id
            updated_order_vo_list = order_dao.admin_view_bill(order_vo)
            return render_template('admin/viewBill.html',updated_order_vo_list=updated_order_vo_list)

        else:
            return admin_logout_session()

    except Exception as ex:
        print("admin_bill_details  route exception occured>>>>>>>>", ex)

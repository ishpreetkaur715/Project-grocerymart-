from flask import request, render_template, redirect, url_for, session

from base import app
from base.com.controller.load_controller import user_load_controller
from base.com.controller.login_controller import admin_login_session, admin_logout_session
from base.com.dao.billing_dao import BillingDAO
from base.com.dao.login_dao import LoginDAO
from base.com.vo.billing_vo import BillingVO
from base.com.vo.login_vo import LoginVO

order_price = 0


@app.route('/user/load_billing_details', methods=['POST'])
def user_load_billing_details():
    try:
        global order_price
        if admin_login_session() == "user":

            category_list, subcategory_list, category_vo_list = user_load_controller()
            order_price = request.form.get('orderPrice')
            print("order_price=", order_price)
            return render_template('user/billing.html', category_list=category_list, subcategory_list=subcategory_list,
                                   category_vo_list=category_vo_list)
        else:
            return admin_logout_session()
    except Exception as ex:
        print("in user_load_billing route exception occured>>>>>>>>>>", ex)


@app.route('/user/insert_billing_details', methods=['POST'])
def user_insert_billing():
    try:
        global order_price
        if admin_login_session() == "user":
            billing_user_firstname = request.form.get('fn')
            billing_user_lastname = request.form.get('ln')
            billing_user_address = request.form.get('Address')
            billing_user_mobile = request.form.get('phoneNumber')
            billing_vo = BillingVO()
            billing_dao = BillingDAO()
            login_vo = LoginVO()
            login_dao = LoginDAO()

            login_vo.login_username = request.cookies.get('login_username')
            login_id = login_dao.find_login_id(login_vo)
            billing_vo.billing_user_firstname = billing_user_firstname
            billing_vo.billing_user_lastname = billing_user_lastname
            billing_vo.billing_user_address = billing_user_address
            billing_vo.billing_user_mobile = billing_user_mobile
            billing_vo.billing_login_id = login_id
            billing_vo_list = billing_dao.search_billing_details(billing_vo)
            if len(billing_vo_list) == 0:
                billing_dao.insert_billing_details(billing_vo)
                session['session_billing_id'] = billing_vo.billing_id
            else:
                session['session_billing_id'] = billing_vo_list[0].billing_id
            return redirect(url_for('user_insert_order', order_price=order_price))
        else:
            return admin_logout_session()
    except Exception as ex:
        print("in user_insert_billing route exception occured>>>>>>>>>>", ex)

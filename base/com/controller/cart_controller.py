from flask import request, render_template, redirect, url_for

from base import app
from base.com.controller.load_controller import user_load_controller
from base.com.controller.login_controller import admin_login_session, admin_logout_session
from base.com.dao.cart_dao import CartDAO
from base.com.dao.login_dao import LoginDAO
from base.com.vo.cart_vo import CartVO
from base.com.vo.login_vo import LoginVO


@app.route('/user/insert_cart', methods=['POST'])
def user_insert_cart():
    try:
        if admin_login_session() == "user":

            cart_quantity = request.form.get('productQuantity')
            cart_price = request.form.get('productTotal')
            cart_product_id = request.form.get('productId')

            login_vo = LoginVO()
            login_dao = LoginDAO()
            cart_vo = CartVO()
            cart_dao = CartDAO()

            login_vo.login_username = request.cookies.get('login_username')
            login_id = login_dao.find_login_id(login_vo)
            cart_vo.cart_login_id = login_id
            cart_vo.cart_quantity = cart_quantity
            cart_vo.cart_price = cart_price
            cart_vo.cart_product_id = cart_product_id
            cart_vo.cart_status = "Pending"
            cart_dao.insert_cart(cart_vo)

            return redirect(url_for('user_view_cart'))
        else:
            return admin_logout_session()
    except Exception as ex:
        print("insert_cart route exception occured>>>>>>>>", ex)


@app.route('/user/view_cart')
def user_view_cart():
    try:
        if admin_login_session() == "user":
            category_list, subcategory_list, category_vo_list = user_load_controller()
            login_vo = LoginVO()
            login_dao = LoginDAO()
            cart_vo = CartVO()
            cart_dao = CartDAO()
            cart_id = request.args.get('cartId')
            cart_vo.cart_id = cart_id
            login_vo.login_username = request.cookies.get('login_username')
            login_id = login_dao.find_login_id(login_vo)
            cart_vo.cart_login_id = login_id
            cart_vo.cart_status = "Pending"
            cart_vo_list = cart_dao.view_cart(cart_vo)
            return render_template('user/addToCart.html', cart_vo_list=cart_vo_list, category_list=category_list,
                                   subcategory_list=subcategory_list, category_vo_list=category_vo_list)
        else:
            return admin_logout_session()

    except Exception as ex:
        print("view_cart route exception occured>>>>>>>>", ex)


@app.route('/user/delete_cart')
def user_delete_cart():
    try:
        if admin_login_session() == "user":
            cart_vo = CartVO()
            cart_dao = CartDAO()
            cart_id = request.args.get('cartId')
            cart_vo.cart_id = cart_id
            cart_dao.delete_cart(cart_id)
            return redirect(url_for('user_view_cart'))
        else:
            return admin_logout_session()
    except Exception as ex:
        print("user_delete_cart route exception occured>>>>>>>>>>", ex)

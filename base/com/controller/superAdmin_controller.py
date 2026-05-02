import os
from base import app
from flask import request, render_template, redirect
from base.com.dao.category_dao import CategoryDAO
from base.com.dao.subcategory_dao import SubCategoryDAO
from base.com.dao.product_dao import ProductDAO
from base.com.dao.city_dao import CityDAO
from base.com.dao.area_dao import AreaDAO
from base.com.dao.feedback_dao import FeedbackDAO
from base.com.dao.complain_dao import ComplainDAO
from base.com.dao.order_dao import OrderDAO
from base.com.vo.order_vo import OrderVO
from base.com.controller.login_controller import admin_login_session, admin_logout_session


@app.route('/superadmin/view_category')
def superadmin_view_category():
    try:
        # if admin_login_session() == "admin":
            category_dao = CategoryDAO()
            category_vo_list = category_dao.view_category()
            print("Admin", category_vo_list)
            return render_template('superAdmin/viewCategory.html',
                                   category_vo_list=category_vo_list)
        # else:
            # return admin_logout_session()

    except Exception as ex:
        print("admin_view_category route exception occured>>>>>>>>", ex)

@app.route('/superadmin/view_subcategory')
def superadmin_view_subcategory():
    try:
        # if admin_login_session() == "admin":
            subcategory_dao = SubCategoryDAO()
            subcategory_vo_list = subcategory_dao.view_subcategory()
            print("subcategory_vo_list>>>>>>>>>>", subcategory_vo_list)
            return render_template('superAdmin/viewSubcategory.html',
                                   subcategory_vo_list=subcategory_vo_list)
        # else:
        #     return admin_logout_session()
    except Exception as ex:
        print("in admin_view_subcategory route exception occured>>>>>>>>>>", ex)

@app.route('/superadmin/view_product')
def superadmin_view_product():
    try:
        # if admin_login_session() == "admin":
            product_dao = ProductDAO()
            product_vo_list = product_dao.view_product()
            return render_template('superAdmin/viewProduct.html',
                                   product_vo_list=product_vo_list)
        # else:
        #     return admin_logout_session()
    except Exception as ex:
        print("admin_view_product route exception occured>>>>>>>>>>", ex)

@app.route('/superadmin/view_city')
def superadmin_view_city():
    try:
        # if admin_login_session() == "admin":
            city_dao = CityDAO()
            city_vo_list = city_dao.view_city()
            return render_template('superAdmin/viewCity.html',
                                   city_vo_list=city_vo_list)
        # else:
        #     return admin_logout_session()
    except Exception as ex:
        print("admin_view_city route exception occured>>>>>>>>>>", ex)
@app.route('/superadmin/view_area')
def superadmin_view_area():
    try:
        # if admin_login_session() == "admin":
            area_dao = AreaDAO()
            area_vo_list = area_dao.view_area()
            return render_template('superAdmin/viewArea.html',
                                   area_vo_list=area_vo_list)
        # else:
        #     return admin_logout_session()
    except Exception as ex:
        print("in admin_view_area route exception occured>>>>>>>>>>", ex)
@app.route("/superadmin/view_feedback")
def superadmin_view_feedback():
    try:
        # if admin_login_session() == 'admin':
            feedback_dao = FeedbackDAO()

            feedback_vo_list = feedback_dao.admin_view_feedback()
            return render_template("superAdmin/viewFeedback.html",
                                   feedback_vo_list=feedback_vo_list)
        # else:
        #     return admin_logout_session()
    except Exception as ex:
        print("in admin_view_feedback route exception occured>>>>>>>>>>", ex)
@app.route("/superadmin/view_complain")
def superadmin_view_complain():
    try:
        # if admin_login_session() == 'admin':
            complain_dao = ComplainDAO()
            complain_vo_list = complain_dao.admin_view_complain()
            return render_template("superAdmin/viewComplain.html",
                                   complain_vo_list=complain_vo_list)
        # else:
        #     return admin_logout_session()
    except Exception as ex:
        print("in admin_view_complain route exception occured>>>>>>>>>>", ex)
@app.route('/superAdmin/load_order_details')
def superadmin_view_order():
    try:
        # if admin_login_session() == "admin":
            order_dao = OrderDAO()
            order_vo_list = order_dao.admin_view_order()
            return render_template('superAdmin/viewOrder.html',
                                   order_vo_list=order_vo_list)
        # else:
        #     return admin_logout_session()

    except Exception as ex:
        print(" admin_view_order route exception occured>>>>>>>>", ex)

@app.route('/superadmin/load_bill_details')
def superadmin_bill_details():
    try:
        # if admin_login_session() == "admin":
            order_vo = OrderVO()
            order_dao = OrderDAO()
            order_id = request.args.get('orderId')
            order_vo.order_id = order_id
            updated_order_vo_list = order_dao.admin_view_bill(order_vo)
            return render_template('admin/viewBill.html',updated_order_vo_list=updated_order_vo_list)

        # else:
        #     return admin_logout_session()

    except Exception as ex:
        print("admin_bill_details  route exception occured>>>>>>>>", ex)

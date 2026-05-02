from flask import request, render_template, redirect, url_for, jsonify

from base import app
from base.com.controller.login_controller import admin_login_session, admin_logout_session
from base.com.dao.area_dao import AreaDAO
from base.com.dao.city_dao import CityDAO
from base.com.vo.area_vo import AreaVO


@app.route('/admin/load_area')
def admin_load_area():
    try:
        if admin_login_session() == "admin":
            city_dao = CityDAO()
            city_vo_list = city_dao.view_city()
            return render_template('admin/addArea.html', city_vo_list=city_vo_list)
        else:
            return admin_logout_session()
    except Exception as ex:
        print("in admin_load_area route exception occured>>>>>>>>>>", ex)


@app.route('/admin/insert_area', methods=['POST'])
def admin_insert_area():
    try:
        if admin_login_session() == "admin":
            area_name = request.form.get('areaName')
            area_pincode = request.form.get('areaPincode')
            area_city_id = request.form.get('areacityId')

            area_vo = AreaVO()
            area_dao = AreaDAO()

            area_vo.area_name = area_name
            area_vo.area_pincode = area_pincode
            area_vo.area_city_id = area_city_id
            area_dao.insert_area(area_vo)
            return redirect(url_for('admin_view_area'))
        else:
            return admin_logout_session()
    except Exception as ex:
        print("in admin_insert_area route exception occured>>>>>>>>>>", ex)


@app.route('/admin/view_area')
def admin_view_area():
    try:
        if admin_login_session() == "admin":
            area_dao = AreaDAO()
            area_vo_list = area_dao.view_area()
            return render_template('admin/viewArea.html', area_vo_list=area_vo_list)
        else:
            return admin_logout_session()
    except Exception as ex:
        print("in admin_view_area route exception occured>>>>>>>>>>", ex)


@app.route('/admin/delete_area')
def admin_delete_area():
    try:
        if admin_login_session() == "admin":
            area_dao = AreaDAO()
            area_id = request.args.get('areaId')
            area_dao.delete_area(area_id)
            return redirect(url_for('admin_view_area'))
        else:
            return admin_logout_session()
    except Exception as ex:
        print("in admin_delete_area route exception occured>>>>>>>>>>", ex)


@app.route('/admin/edit_area')
def admin_edit_area():
    try:
        if admin_login_session() == "admin":
            area_vo = AreaVO()
            area_dao = AreaDAO()
            city_dao = CityDAO()

            area_id = request.args.get('areaId')
            area_vo.area_id = area_id
            area_vo_list = area_dao.edit_area(area_vo)
            city_vo_list = city_dao.view_city()
            return render_template('admin/editArea.html', city_vo_list=city_vo_list,
                                   area_vo_list=area_vo_list)
        else:
            return admin_logout_session()
    except Exception as ex:
        print("in admin_edit_area route exception occured>>>>>>>>>>", ex)


@app.route('/admin/update_area', methods=['POST'])
def admin_update_area():
    try:
        if admin_login_session() == "admin":
            area_id = request.form.get('areaId')
            area_name = request.form.get('areaName')
            area_pincode = request.form.get('areaPincode')
            area_city_id = request.form.get('areaCityId')

            area_vo = AreaVO()
            area_dao = AreaDAO()

            area_vo.area_id = area_id
            area_vo.area_name = area_name
            area_vo.area_pincode = area_pincode
            area_vo.area_city_id = area_city_id
            area_dao.update_area(area_vo)
            return redirect(url_for('admin_view_area'))
        else:
            return admin_logout_session()
    except Exception as ex:
        print("in admin_update_area route exception occured>>>>>>>>>>", ex)


@app.route('/user/ajax_area_city')
def user_ajax_area_city():
    try:
        area_vo = AreaVO()
        area_dao = AreaDAO()
        area_city_id = request.args.get('userCityId')
        area_vo.area_city_id = area_city_id
        area_vo_list = area_dao.view_ajax_area_city(area_vo)
        ajax_area_city = [i.as_dict() for i in area_vo_list]
        return jsonify(ajax_area_city)
    except Exception as ex:
        print("user_ajax_area_city route exception occured>>>>>>>>>>", ex)

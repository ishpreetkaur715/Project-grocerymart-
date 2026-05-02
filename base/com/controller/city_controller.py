from flask import request, render_template, redirect

from base import app
from base.com.controller.login_controller import admin_logout_session, admin_login_session
from base.com.dao.city_dao import CityDAO
from base.com.vo.city_vo import CityVO


@app.route('/admin/load_city')
def admin_load_city():
    try:
        if admin_login_session() == "admin":
            return render_template('admin/addCity.html')
        else:
            return admin_logout_session()
    except Exception as ex:
        print("admin_load_city route exception occured>>>>>>>>>>", ex)


@app.route('/admin/insert_city', methods=['POST'])
def admin_insert_city():
    try:
        if admin_login_session() == "admin":
            city_name = request.form.get('cityName')
            state_name = request.form.get('stateName')

            city_vo = CityVO()
            city_dao = CityDAO()

            city_vo.city_name = city_name
            city_vo.state_name = state_name
            city_dao.insert_city(city_vo)
            return redirect('/admin/view_city')
        else:
            return admin_logout_session()
    except Exception as ex:
        print("admin_insert_city route exception occured>>>>>>>>>>", ex)


@app.route('/admin/view_city')
def admin_view_city():
    try:
        if admin_login_session() == "admin":
            city_dao = CityDAO()
            city_vo_list = city_dao.view_city()
            return render_template('admin/viewCity.html', city_vo_list=city_vo_list)
        else:
            return admin_logout_session()
    except Exception as ex:
        print("admin_view_city route exception occured>>>>>>>>>>", ex)


@app.route('/admin/delete_city')
def admin_delete_city():
    try:
        if admin_login_session() == "admin":
            city_vo = CityVO()
            city_dao = CityDAO()
            city_id = request.args.get('cityId')
            city_vo.city_id = city_id
            city_dao.delete_city(city_vo)
            return redirect('/admin/view_city')
        else:
            return admin_logout_session()
    except Exception as ex:
        print("admin_delete_city route exception occured>>>>>>>>>>", ex)


@app.route('/admin/edit_city')
def admin_edit_city():
    try:
        if admin_login_session() == "admin":
            city_vo = CityVO()
            city_dao = CityDAO()

            city_id = request.args.get('cityId')
            city_vo.city_id = city_id
            city_vo_list = city_dao.edit_city(city_vo)
            print("in admin_edit_city city_vo_list>>>>>>", city_vo_list)
            print("in admin_edit_city type of city_vo_list>>>>>>>", type(city_vo_list))
            return render_template('admin/editCity.html', city_vo_list=city_vo_list)
        else:
            return admin_logout_session()
    except Exception as ex:
        print("admin_edit_city route exception occured>>>>>>>>>>", ex)


@app.route('/admin/update_city', methods=['POST'])
def admin_update_city():
    try:
        if admin_login_session() == "admin":
            city_id = request.form.get('cityId')
            city_name = request.form.get('cityName')
            state_name = request.form.get('stateName')

            city_vo = CityVO()
            city_dao = CityDAO()

            city_vo.city_id = city_id
            city_vo.city_name = city_name
            city_vo.state_name = state_name
            city_dao.update_city(city_vo)
            return redirect('/admin/view_city')
        else:
            return admin_logout_session()
    except Exception as ex:
        print("admin_update_city route exception occured>>>>>>>>>>", ex)

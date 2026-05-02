import os
from flask import request, render_template, redirect
from werkzeug.utils import secure_filename
from base import app
from base.com.controller.login_controller import admin_login_session, admin_logout_session
from base.com.dao.category_dao import CategoryDAO
from base.com.vo.category_vo import CategoryVO
from base.com.vo.login_vo import LoginVO
CATEGORY_FOLDER = 'base/static/adminResources/category/'
app.config['CATEGORY_FOLDER'] = CATEGORY_FOLDER


@app.route('/admin/load_category')
def admin_load_category():
    try:
        if admin_login_session() == "seller":
            return render_template('admin/addCategory.html')
        else:
            return admin_logout_session()
    except Exception as ex:
        print("admin_load_category route exception occured>>>>>>>>", ex)


@app.route('/admin/insert_category', methods=['POST'])
def admin_insert_category():
    # try:
        if admin_login_session() == "seller":
            category_name = request.form['categoryName']
            category_description = request.form['categoryDescription']
            category_image = request.files.get('categoryImage')

            category_image_name = secure_filename(category_image.filename)
            category_image_path = os.path.join(app.config['CATEGORY_FOLDER'])
            category_image.save(os.path.join(category_image_path, category_image_name))

            print(category_name, category_description)
            category_vo = CategoryVO()
            category_dao = CategoryDAO()

            category_vo.category_name = category_name
            category_vo.category_description = category_description
            category_vo.category_image_name = category_image_name
            category_vo.category_image_path = category_image_path.replace("base", "..")

            category_dao.insert_category(category_vo)

            print(category_vo.category_name, category_vo.category_login_id)
            return redirect('/admin/view_category')
            # return render_template('admin/viewCategory.html')
        # else:
        #     return admin_logout_session()
    # except Exception as ex:
    #     print("admin_insert_category route exception occured>>>>>>>>", ex)


@app.route('/admin/view_category')
def admin_view_category():
    try:
        if admin_login_session() == "seller":
            category_dao = CategoryDAO()
            category_vo_list = category_dao.view_category()
            print("++++Admin", category_vo_list)
            return render_template('admin/viewCategory.html', category_vo_list=category_vo_list)
        else:
            return admin_logout_session()

    except Exception as ex:
        print("admin_view_category route exception occured>>>>>>>>", ex)


@app.route('/admin/delete_category')
def admin_delete_category():
    try:
        if admin_login_session() == "admin":
            category_vo = CategoryVO()
            category_dao = CategoryDAO()

            category_id = request.args.get('categoryId')
            print("In delete category>>>>>>>>>>>>>>", category_id)
            category_vo.category_id = category_id
            category_dao.delete_category(category_vo)
            return redirect('/admin/view_category')
        else:
            return admin_logout_session()
    except Exception as ex:
        print("admin_delete_category route exception occured>>>>>>>>>>", ex)


@app.route('/admin/edit_category', methods=['GET'])
def admin_edit_category():
    try:
        if admin_login_session() == "admin":
            category_vo = CategoryVO()
            category_dao = CategoryDAO()

            category_id = request.args.get('categoryId')
            category_vo.category_id = category_id
            category_vo_list = category_dao.edit_category(category_vo)
            print("in admin_edit_category category_vo_list>>>>>>", category_vo_list)
            print("in admin_edit_category type of category_vo_list>>>>>>>", type(category_vo_list))
            return render_template('admin/editCategory.html', category_vo_list=category_vo_list)
        else:
            return admin_logout_session()
    except Exception as ex:
        print("admin_edit_category route exception occured>>>>>>>>>>", ex)


@app.route('/admin/update_category', methods=['POST'])
def admin_update_category():
    try:
        if admin_login_session() == "admin":
            category_id = request.form.get('categoryId')
            category_name = request.form.get('categoryName')
            category_description = request.form.get('categoryDescription')

            category_vo = CategoryVO()
            category_dao = CategoryDAO()

            category_vo.category_id = category_id
            category_vo.category_name = category_name
            category_vo.category_description = category_description
            category_dao.update_category(category_vo)
            return redirect('/admin/view_category')
        else:
            return admin_logout_session()
    except Exception as ex:
        print("admin_update_category route exception occured>>>>>>>>>>",ex)

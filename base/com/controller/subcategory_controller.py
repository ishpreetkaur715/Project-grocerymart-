import os

from flask import request, render_template, redirect, url_for
from werkzeug.utils import secure_filename

from base import app
from base.com.controller.login_controller import admin_logout_session, admin_login_session
from base.com.dao.category_dao import CategoryDAO
from base.com.dao.subcategory_dao import SubCategoryDAO
from base.com.vo.subcategory_vo import SubCategoryVO

SUBCATEGORY_FOLDER = 'base/static/adminResources/subcategory/'
app.config['SUBCATEGORY_FOLDER'] = SUBCATEGORY_FOLDER


@app.route('/admin/load_subcategory')
def admin_load_subcategory():
    try:
        if admin_login_session() == "admin":
            category_dao = CategoryDAO()
            category_vo_list = category_dao.view_category()
            return render_template('admin/addSubcategory.html', category_vo_list=category_vo_list)
        else:
            return admin_logout_session()
    except Exception as ex:
        print("in admin_load_subcategory route exception occured>>>>>>>>>>", ex)


@app.route('/admin/insert_subcategory', methods=['POST'])
def admin_insert_subcategory():
    try:
        if admin_login_session() == "admin":
            subcategory_name = request.form.get('subCategoryName')
            subcategory_description = request.form.get('subCategoryDescription')
            subcategory_category_id = request.form.get('subcategoryCategoryId')
            subcategory_image = request.files.get('subcategoryImage')

            subcategory_image_name = secure_filename(subcategory_image.filename)
            subcategory_image_path = os.path.join(app.config['SUBCATEGORY_FOLDER'])
            subcategory_image.save(os.path.join(subcategory_image_path, subcategory_image_name))

            subcategory_vo = SubCategoryVO()
            subcategory_dao = SubCategoryDAO()

            subcategory_vo.subcategory_name = subcategory_name
            subcategory_vo.subcategory_description = subcategory_description
            subcategory_vo.subcategory_image_name = subcategory_image_name
            subcategory_vo.subcategory_image_path = subcategory_image_path.replace("base", "..")
            subcategory_vo.subcategory_category_id = subcategory_category_id
            subcategory_dao.insert_subcategory(subcategory_vo)
            return redirect(url_for('admin_view_subcategory'))
        else:
            return admin_logout_session()
    except Exception as ex:
        print("in admin_insert_subcategory route exception occured>>>>>>>>>>", ex)


@app.route('/admin/view_subcategory')
def admin_view_subcategory():
    try:
        if admin_login_session() == "admin":
            subcategory_dao = SubCategoryDAO()
            subcategory_vo_list = subcategory_dao.view_subcategory()
            print("subcategory_vo_list>>>>>>>>>>", subcategory_vo_list)
            return render_template('admin/viewSubcategory.html', subcategory_vo_list=subcategory_vo_list)
        else:
            return admin_logout_session()
    except Exception as ex:
        print("in admin_view_subcategory route exception occured>>>>>>>>>>", ex)


@app.route('/admin/delete_subcategory')
def admin_delete_subcategory():
    try:
        if admin_login_session() == "admin":
            subcategory_dao = SubCategoryDAO()
            subcategory_id = request.args.get('subCategoryId')
            subcategory_dao.delete_subcategory(subcategory_id)
            return redirect(url_for('admin_view_subcategory'))
        else:
            return admin_logout_session()
    except Exception as ex:
        print("in admin_delete_subcategory route exception occured>>>>>>>>>>", ex)


@app.route('/admin/edit_subcategory')
def admin_edit_subcategory():
    try:
        if admin_login_session() == "admin":
            subcategory_vo = SubCategoryVO()
            subcategory_dao = SubCategoryDAO()
            category_dao = CategoryDAO()

            subcategory_id = request.args.get('subCategoryId')
            subcategory_vo.subcategory_id = subcategory_id
            subcategory_vo_list = subcategory_dao.edit_subcategory(subcategory_vo)
            category_vo_list = category_dao.view_category()
            return render_template('admin/editSubcategory.html', category_vo_list=category_vo_list,
                                   subcategory_vo_list=subcategory_vo_list)
        else:
            return admin_logout_session()
    except Exception as ex:
        print("in admin_edit_subcategory route exception occured>>>>>>>>>>", ex)


@app.route('/admin/update_subcategory', methods=['POST'])
def admin_update_subcategory():
    try:
        if admin_login_session() == "admin":
            subcategory_id = request.form.get('subCategoryId')
            subcategory_name = request.form.get('subCategoryName')
            subcategory_description = request.form.get('subCategoryDescription')
            subcategory_category_id = request.form.get('subcategoryCategoryId')

            subcategory_vo = SubCategoryVO()
            subcategory_dao = SubCategoryDAO()

            subcategory_vo.subcategory_id = subcategory_id
            subcategory_vo.subcategory_name = subcategory_name
            subcategory_vo.subcategory_description = subcategory_description
            subcategory_vo.subcategory_category_id = subcategory_category_id
            subcategory_dao.update_subcategory(subcategory_vo)
            return redirect(url_for('admin_view_subcategory'))
        else:
            return admin_logout_session()
    except Exception as ex:
        print("in admin_update_subcategory route exception occured>>>>>>>>>>", ex)

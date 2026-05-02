import random
import smtplib
import string
from datetime import timedelta
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText

from flask import render_template, redirect, request, url_for, make_response, flash, session

from base import app
from base.com.controller.load_controller import user_load_controller
from base.com.dao.login_dao import LoginDAO
from base.com.vo.login_vo import LoginVO
from base.com.dao.user_dao import UserDAO
from base.com.dao.order_dao import OrderDAO
from base.com.dao.complain_dao import ComplainDAO
from base.com.dao.feedback_dao import FeedbackDAO

global_loginvo_list = []
global_login_secretkey_set = {0}


@app.route('/', methods=['GET'])
def admin_load_login():
    try:
        return render_template('user/login.html')
    except Exception as ex:
        print("admin_load_login route exception occured>>>>>>>>>>", ex)


@app.route("/admin/validate_login", methods=['POST'])
def admin_validate_login():
    try:
        global global_loginvo_list
        global global_login_secretkey_set

        login_username = request.form.get('loginUsername')
        login_password = request.form.get('loginPassword')
        login_vo = LoginVO()
        login_dao = LoginDAO()
        login_vo.login_username = login_username
        login_vo.login_password = login_password

        login_vo_list = login_dao.validate_login(login_vo)
        login_list = [i.as_dict() for i in login_vo_list]
        print("in admin_validate_login login_list>>>>>>>>>>>", login_list)
        len_login_list = len(login_list)
        if len_login_list == 0:
            error_message = 'username or password is incorrect !'
            flash(error_message)
            return redirect('/')
        elif login_list[0]['login_status'] == 'inactive':
            error_message = 'You have been temporarily blocked by website admin !'
            flash(error_message)
            return redirect('/')
        else:
            for row1 in login_list:
                login_id = row1['login_id']
                login_username = row1['login_username']
                login_role = row1['login_role']
                login_secretkey = row1['login_secretkey']
                login_vo_dict = {
                    login_secretkey: {'login_username': login_username, 'login_role': login_role, 'login_id': login_id}}
                if len(global_loginvo_list) != 0:
                    for i in global_loginvo_list:
                        tempList = list(i.keys())
                        global_login_secretkey_set.add(tempList[0])
                    login_secretkey_list = list(global_login_secretkey_set)
                    if login_secretkey not in login_secretkey_list:
                        global_loginvo_list.append(login_vo_dict)
                else:
                    global_loginvo_list.append(login_vo_dict)
                if login_role == 'admin':
                    response = make_response(redirect(url_for('admin_load_dashboard')))
                    response.set_cookie('login_secretkey', value=login_secretkey, max_age=timedelta(minutes=30))
                    response.set_cookie('login_username', value=login_username, max_age=timedelta(minutes=30))
                    login_secretkey = request.cookies.get('login_secretkey')
                    login_username = request.cookies.get('login_username')
                    print("in admin_validate_login login_secretkey>>>>>>>>>>>>>>>", login_secretkey)
                    print("in admin_validate_login login_username>>>>>>>>>>>>>>>", login_username)
                    return response

                elif login_role == 'user':
                    response = make_response(redirect(url_for('user_load_dashboard')))
                    response.set_cookie('login_secretkey', value=login_secretkey, max_age=timedelta(minutes=30))
                    response.set_cookie('login_username', value=login_username, max_age=timedelta(minutes=30))
                    login_secretkey = request.cookies.get('login_secretkey')
                    login_username = request.cookies.get('login_username')
                    print("in admin_validate_login login_secretkey>>>>>>>>>>>>>>>", login_secretkey)
                    print("in admin_validate_login login_username>>>>>>>>>>>>>>>", login_username)
                    return response

                elif login_role == 'seller':
                    response = make_response(redirect(url_for(
                        'seller_load_dashboard')))
                    response.set_cookie('login_secretkey', value=login_secretkey, max_age=timedelta(minutes=30))
                    response.set_cookie('login_username', value=login_username, max_age=timedelta(minutes=30))
                    login_secretkey = request.cookies.get('login_secretkey')
                    login_username = request.cookies.get('login_username')
                    print("in admin_validate_login login_secretkey>>>>>>>>>>>>>>>", login_secretkey)
                    print("in admin_validate_login login_username>>>>>>>>>>>>>>>", login_username)
                    return response
                else:
                    return redirect(url_for('admin_logout_session'))
    except Exception as ex:
        print("admin_validate_login route exception occured>>>>>>>>>>", ex)


@app.route('/admin/load_dashboard', methods=['GET'])
def admin_load_dashboard():
    try:
        if admin_login_session() == 'admin':
            user_dao=UserDAO()
            order_dao=OrderDAO()
            complain_dao=ComplainDAO()
            feedback_dao=FeedbackDAO()
            count_user=user_dao.count_user()
            count_order=order_dao.count_order()
            count_complain=complain_dao.count_complain()
            count_feedback=feedback_dao.count_feedback()
            return render_template('superAdmin/index.html',count_user=count_user,
                                   count_order=count_order,count_complain=count_complain,count_feedback=count_feedback)
        else:
            return redirect(url_for('admin_logout_session'))
    except Exception as ex:
        print("admin_load_dashboard route exception occured>>>>>>>>>>", ex)


@app.route('/user/load_dashboard', methods=['GET'])
def user_load_dashboard():
    try:
        if admin_login_session() == 'user':
            category_list, subcategory_list, category_vo_list = user_load_controller()
            return render_template('user/index.html', category_list=category_list, subcategory_list=subcategory_list,
                                   category_vo_list=category_vo_list)
        else:
            return admin_logout_session()

    except Exception as ex:
        print("admin_load_dashboard route exception occured>>>>>>>>>>", ex)

@app.route('/seller/load_dashboard', methods=['GET'])
def seller_load_dashboard():
    try:
        if admin_login_session() == 'seller':
            print("load ++++++++++++++",admin_validate_login_username)

            # category_list, subcategory_list, category_vo_list = user_load_controller()
            return render_template('admin/index.html')
                                   # category_list=category_list, subcategory_list=subcategory_list,
                                   # category_vo_list=category_vo_list)
        else:
            return admin_logout_session()

    except Exception as ex:
        print("admin_load_dashboard route exception occured>>>>>>>>>>", ex)



@app.route('/admin/login_session')
def admin_login_session():
    try:
        global global_loginvo_list
        login_role_flag = ""
        print("before login_role_flag=", login_role_flag)
        print("before len(login_role_flag)>>>>>>>>>>", len(login_role_flag))

        login_secretkey = request.cookies.get('login_secretkey')
        print("in admin_login_session login_secretkey>>>>>>>>>", login_secretkey)

        if login_secretkey is None:
            return redirect('/')
        for i in global_loginvo_list:
            if login_secretkey in i.keys():
                if i[login_secretkey]['login_role'] == 'admin':
                    login_role_flag = "admin"
                elif i[login_secretkey]['login_role'] == 'user':
                    login_role_flag = "user"
                elif i[login_secretkey]['login_role'] == 'seller':
                    login_role_flag = "seller"

        print("after login_role_flag>>>>>>>>>>", login_role_flag)
        print("after len(login_role_flag)>>>>>>>>>>", len(login_role_flag))

        if len(login_role_flag) != 0:
            print("<<<<<<<<<<<<<<<<True>>>>>>>>>>>>>>>>>>>>")
        return login_role_flag

    except Exception as ex:
        print("admin_login_session route exception occured>>>>>>>>>>", ex)


@app.route("/admin/logout_session", methods=['GET'])
def admin_logout_session():
    try:
        global global_loginvo_list
        login_secretkey = request.cookies.get('login_secretkey')
        login_username = request.cookies.get('login_username')
        print("in admin_logout_session login_secretkey>>>>>>>>>", login_secretkey)
        print("in admin_logout_session login_username>>>>>>>>>", login_username)
        print("in admin_logout_session type of login_secretkey>>>>>>>>>", type(login_secretkey))
        print("in admin_logout_session type of login_username>>>>>>>>>", type(login_username))

        response = make_response(redirect('/'))
        if login_secretkey is not None and login_username is not None:
            response.set_cookie('login_secretkey', login_secretkey, max_age=0)
            response.set_cookie('login_username', login_username, max_age=0)
            for i in global_loginvo_list:
                if login_secretkey in i.keys():
                    global_loginvo_list.remove(i)
                    print("in admin_logout_session global_loginvo_list>>>>>>>>>>>>>>>", global_loginvo_list)
                    break

        return response
    except Exception as ex:
        print("in admin_logout_session route exception occured>>>>>>>>>>", ex)


@app.route("/admin/block_user", methods=['GET'])
def admin_block_user():
    try:
        if admin_login_session() == 'admin':

            login_vo = LoginVO()
            login_dao = LoginDAO()

            login_id = request.args.get('loginId')
            login_vo.login_id = login_id
            login_vo.login_status = 'inactive'
            login_dao.update_login(login_vo)
            return redirect(url_for('admin_view_customer'))
        else:
            return admin_logout_session()
    except Exception as ex:
        print("admin_block_user route exception occured>>>>>>>>>>", ex)


@app.route("/admin/unblock_user", methods=['GET'])
def admin_unblock_user():
    try:
        if admin_login_session() == 'admin':

            login_vo = LoginVO()
            login_dao = LoginDAO()

            login_id = request.args.get('loginId')
            login_vo.login_id = login_id
            login_vo.login_status = 'active'
            login_dao.update_login(login_vo)
            return redirect(url_for('admin_view_customer'))
        else:
            return admin_logout_session()
    except Exception as ex:
        print("admin_unblock_user route exception occured>>>>>>>>>>", ex)


@app.route('/user/load_forget_password', methods=['GET'])
def user_load_forget_password():
    try:
        return render_template('user/forgetPassword.html')
    except Exception as ex:
        print("user_load_forget_password route exception occured>>>>>>>>>>", ex)


@app.route('/admin/validate_login_username', methods=['post'])
def admin_validate_login_username():
    try:
        login_username = request.form.get("loginUsername")
        print("++++++login",login_username)
        login_dao = LoginDAO()
        login_vo = LoginVO()

        login_vo.login_username = login_username
        login_vo_list = login_dao.login_validate_username(login_vo)
        login_list = [i.as_dict() for i in login_vo_list]
        print("in admin_validate_login_username login_list>>>>>>>>>>>", login_list)
        len_login_list = len(login_list)
        if len_login_list == 0:
            error_message = 'username is incorrect !'
            flash(error_message)
            return redirect(url_for('user_load_forget_password'))
        else:
            for row in login_list:
                login_id = row['login_id']
                print(login_id)
                session['login_id'] = login_id
                login_username = row['login_username']
                print(login_username)
                sender = "grocerymart@gmail.com"
                receiver = login_username
                msg = MIMEMultipart()
                msg['From'] = sender
                msg['To'] = receiver
                msg['Subject'] = "RESET PASSWORD"
                login_password = ''.join((random.choice(string.ascii_letters + string.digits)) for x in range(8))
                message = str(login_password)
                print(message)
                msg.attach(MIMEText(message, 'plain'))
                server = smtplib.SMTP('smtp.gmail.com', 587)
                server.starttls()
                server.login(sender, "Admin@123")
                text = msg.as_string()
                server.sendmail(sender, receiver, text)
                server.quit()

                login_id = session['login_id']
                print("login_id>>>>>>>>>>>>", login_id)
                login_dao = LoginDAO()
                login_vo = LoginVO()
                login_vo.login_id = login_id
                login_vo.login_password = login_password
                login_dao.update_login(login_vo)

                return redirect('/')
    except Exception as ex:
        print("admin_validate_login_username route exception occured>>>>>>>>>>", ex)
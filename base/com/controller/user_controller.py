import random
import string

from flask import render_template, request, flash, redirect

from base import app
from base.com.controller.login_controller import admin_login_session, admin_logout_session
from base.com.dao.city_dao import CityDAO
from base.com.dao.login_dao import LoginDAO
from base.com.dao.user_dao import UserDAO
from base.com.vo.login_vo import LoginVO
from base.com.vo.user_vo import UserVO
from base.com.dao.area_dao import AreaDAO


@app.route('/user/register', methods=['GET'])
def admin_load_user():
    try:
        city_dao = CityDAO()
        area_dao=AreaDAO()
        city_vo_list = city_dao.view_city()
        area_vo_list = area_dao.view_area()
        return render_template('user/register.html', city_vo_list=city_vo_list,area_vo_list=area_vo_list)
    except Exception as ex:
        print("in admin_load_user route exception occured>>>>>>>>>>", ex)


@app.route('/user/insert_user', methods=['POST'])
def user_insert_user():
    try:
        login_vo = LoginVO()
        login_dao = LoginDAO()

        user_vo = UserVO()
        user_dao = UserDAO()

        login_username = request.form.get('loginUsername')
        user_firstname = request.form.get('userFirstname')
        user_lastname = request.form.get('userLastname')
        user_address = request.form.get('userAddress')
        user_gender = request.form.get('userGender')
        user_city = request.form.get('userCity')
        user_area = request.form.get('userArea')
        login_password = request.form.get('loginUserPassword')
        # login_password = ''.join((random.choice(string.ascii_letters + string.digits)) for x in range(8))
        print("in admin_insert_user login_password>>>>>>>>>", login_password)

        # sender = "mistrydarshan143@gmail.com"
        # receiver = login_username
        # msg = MIMEMultipart()
        # msg['From'] = sender
        # msg['To'] = receiver
        # msg['Subject'] = "YOUR LOGIN PASSWORD IS:"
        # msg.attach(MIMEText(login_password, 'plain'))
        #
        # server = smtplib.SMTP('smtp.gmail.com', 587)
        # server.starttls()
        # server.login(sender, "Admin@123")
        # text = msg.as_string()
        # server.sendmail(sender, receiver, text)
        # server.quit()

        login_secretkey = ''.join((random.choice(string.ascii_letters + string.digits)) for x in range(32))
        print("in admin_insert_user login_secretkey>>>>>>>", login_secretkey)
        login_vo_list = login_dao.view_login()
        print("in admin_insert_user login_vo_list>>>>>>", login_vo_list)
        if len(login_vo_list) != 0:
            for i in login_vo_list:
                if i.login_secretkey == login_secretkey:
                    login_secretkey = ''.join(
                        (random.choice(string.ascii_letters + string.digits)) for x in range(32))
                elif i.login_username == login_username:
                    error_message = "The username is already exists !"
                    flash(error_message)
                    return redirect('/user/register')

        login_vo.login_username = login_username
        login_vo.login_password = login_password
        login_vo.login_role = "user"
        login_vo.login_status = "active"
        login_vo.login_secretkey = login_secretkey
        login_dao.insert_login(login_vo)

        user_vo.user_firstname = user_firstname
        user_vo.user_lastname = user_lastname
        user_vo.user_gender = user_gender
        user_vo.user_address = user_address
        user_vo.user_city = user_city
        user_vo.user_area = user_area

        user_vo.user_login_id = login_vo.login_id
        user_dao.insert_user(user_vo)

        return render_template("user/login.html")
    except Exception as ex:
        print("in admin_insert_user route exception occured>>>>>>>>>>", ex)


@app.route('/admin/view_customer')
def admin_view_customer():
    try:
        if admin_login_session() == "admin":
            user_dao = UserDAO()
            user_vo_list = user_dao.view_user()
            return render_template('admin/viewCustomer.html', user_vo_list=user_vo_list)
        else:
            return admin_logout_session()
    except Exception as ex:
        print("user_view_customer route exception occured>>>>>>>>>>", ex)

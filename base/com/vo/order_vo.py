from base import db
from base.com.vo.billing_vo import BillingVO
from base.com.vo.login_vo import LoginVO
from base.com.vo.user_vo import UserVO


class OrderVO(db.Model):
    __tablename__ = 'order_table'
    order_id = db.Column('order_id', db.Integer, primary_key=True, autoincrement=True)
    order_number = db.Column('order_no', db.String(100), nullable=False)
    order_datetime = db.Column('order_datetime', db.DateTime, nullable=False)
    order_shipped_date = db.Column('order_shipped_date', db.Date, nullable=False)
    order_status = db.Column('order_status', db.String(100), nullable=False)
    order_cart_id = db.Column('order_cart_id', db.String(255), nullable=False)
    order_login_id = db.Column('order_login_id', db.Integer, db.ForeignKey(LoginVO.login_id))
    order_billing_id = db.Column('order_billing_id', db.Integer, db.ForeignKey(BillingVO.billing_id))
    order_price = db.Column('order_price', db.Float, nullable=False)
    order_user_id = db.Column('order_user_id', db.Integer, db.ForeignKey(UserVO.user_id))

    def as_dict(self):
        return {
            'order_id': self.order_id,
            'order_number': self.order_number,
            'order_datetime': self.order_datetime,
            'order_shipped_date': self.order_shipped_date,
            'order_status': self.order_status,
            'order_cart_id': self.order_cart_id,
            'order_login_id': self.order_login_id,
            'order_price': self.order_price,
            'order_billing_id': self.order_billing_id,
            'order_user_id': self.order_user_id
        }


db.create_all()

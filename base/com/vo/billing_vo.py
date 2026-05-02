from base import db
from base.com.vo.login_vo import LoginVO


class BillingVO(db.Model):
    __tablename__ = 'billing_table'

    billing_id = db.Column('billing_id', db.Integer, primary_key=True, autoincrement=True)
    billing_user_firstname = db.Column('billing_user_firstname', db.String(100), nullable=False)
    billing_user_lastname = db.Column('billing_user_lastname', db.String(100), nullable=False)
    billing_user_address = db.Column('billing_user_address', db.String(255), nullable=False)
    billing_user_mobile = db.Column('billing_user_mobile', db.String(100), nullable=False)
    billing_login_id = db.Column('billing_login_id', db.Integer, db.ForeignKey(LoginVO.login_id))

    def as_dict(self):
        return {
            'billing_id': self.billing_id,
            'billing_user_firstname': self.billing_user_firstname,
            'billing_user_lastname': self.billing_user_lastname,
            'billing_user_address': self.billing_user_address,
            'billing_user_mobile': self.billing_user_mobile,
            'billing_login_id': self.billing_login_id
        }


db.create_all()

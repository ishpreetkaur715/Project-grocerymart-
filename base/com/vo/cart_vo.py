from base import db
from base.com.vo.login_vo import LoginVO
from base.com.vo.product_vo import ProductVO
from base.com.vo.user_vo import UserVO


class CartVO(db.Model):
    __tablename__ = 'cart_table'
    cart_id = db.Column('cart_id', db.Integer, primary_key=True, autoincrement=True)
    cart_price = db.Column('cart_price', db.Integer, nullable=True)
    cart_quantity = db.Column('cart_quantity', db.Integer, nullable=True)
    cart_product_id = db.Column('cart_product_id', db.Integer, db.ForeignKey(ProductVO.product_id))
    cart_login_id = db.Column('cart_login_id', db.Integer, db.ForeignKey(LoginVO.login_id))
    cart_status = db.Column('cart_status', db.String(255), nullable=False)
    cart_user_id = db.Column('cart_user_id', db.Integer, db.ForeignKey(UserVO.user_id))


    def as_dict(self):
        return {
            'cart_id': self.cart_id,
            'cart_price': self.cart_price,
            'cart_quantity': self.cart_quantity,
            'cart_product_id': self.cart_product_id,
            'cart_login_id': self.cart_login_id,
            'cart_status': self.cart_status,
            'cart_user_id': self.cart_user_id
        }


db.create_all()

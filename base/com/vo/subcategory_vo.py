from base import db
from base.com.vo.category_vo import CategoryVO
from base.com.vo.user_vo import UserVO
from base.com.vo.login_vo import LoginVO

class SubCategoryVO(db.Model):
    __tablename__ = 'subcategory_table'
    subcategory_id = db.Column('subcategory_id', db.Integer, primary_key=True, autoincrement=True)
    subcategory_name = db.Column('subcategory_name', db.String(100), nullable=False)
    subcategory_description = db.Column('subcategory_description', db.Text,
                                        nullable=False)
    subcategory_image_name = db.Column('subcategory_image_name', db.String(100), nullable=True)
    subcategory_image_path = db.Column('subcategory_image_path', db.String(100), nullable=True)
    subcategory_category_id = db.Column('subcategory_category_id', db.Integer, db.ForeignKey(CategoryVO.category_id))
    subcategory_user_id = db.Column('subcategory_user_id', db.Integer, db.ForeignKey(UserVO.user_id))
    subcategory_login_id = db.Column('subcategory_login_id', db.Integer, db.ForeignKey(LoginVO.login_id), nullable=False)

    def as_dict(self):
        return {
            'subcategory_id': self.subcategory_id,
            'subcategory_name': self.subcategory_name,
            'subcategory_description': self.subcategory_description,
            'subcategory_image_name': self.subcategory_image_name,
            'subcategory_image_path': self.subcategory_image_path,
            'subcategory_category_id': self.subcategory_category_id,
            'subcategory_user_id': self.subcategory_user_id,
            'subcategory_login_id': self.subcategory_login_id
        }


db.create_all()

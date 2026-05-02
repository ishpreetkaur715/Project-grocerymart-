from base import db
from base.com.vo.login_vo import LoginVO

class CategoryVO(db.Model):
    __tablename__ = 'category_table'
    category_id = db.Column('category_id', db.Integer, primary_key=True, autoincrement=True)
    category_name = db.Column('category_name', db.String(100), nullable=False)
    category_description = db.Column('category_description', db.Text,
                                     nullable=False)
    category_image_name = db.Column('category_image_name', db.String(100), nullable=True)
    category_image_path = db.Column('category_image_path', db.String(100), nullable=True)
    category_login_id = db.Column('category_login_id', db.Integer, db.ForeignKey(LoginVO.login_id),nullable=False)
    # seller_categories = db.session.query(CategoryVO).join(UserVO).filter(UserVO.role == 'seller').all()

    def as_dict(self):
        return {
            'category_id': self.category_id,
            'category_name': self.category_name,
            'category_description': self.category_description,
            'category_image_name': self.category_image_name,
            'category_image_path': self.category_image_path,
            'category_login_id': self.category_login_id
        }


db.create_all()

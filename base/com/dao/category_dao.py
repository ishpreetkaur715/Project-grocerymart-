from base import db
from base.com.vo.category_vo import CategoryVO
from base.com.vo.login_vo import LoginVO

class CategoryDAO:
    def insert_category(self, category_vo):
        db.session.add(category_vo)
        seller_categories = db.session.query(CategoryVO).join(LoginVO).filter(LoginVO.login_role == 'seller')
        db.session.commit()
        return seller_categories

    # def insert_category(self, category_vo, user_login_id):
    #     category_vo.login_id = user_login_id  # Make sure to associate category with seller
    #     db.session.add(category_vo)
    #     db.session.commit()
    #
    #     seller_categories = (
    #         db.session.query(CategoryVO)
    #         .filter(CategoryVO.login_id == user_login_id)
    #         .all()
    #     )
    #
    #     return seller_categories

    def view_category(self):
        category_vo_list = CategoryVO.query.all()
        return category_vo_list

    def delete_category(self, category_vo):
        category_vo_list = CategoryVO.query.get(category_vo.category_id)
        db.session.delete(category_vo_list)
        db.session.commit()

    def edit_category(self, category_vo):
        category_vo_list = CategoryVO.query.filter_by(category_id=category_vo.category_id).all()
        return category_vo_list

    def update_category(self, category_vo):
        db.session.merge(category_vo)
        db.session.commit()

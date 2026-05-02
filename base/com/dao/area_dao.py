from base import db
from base.com.vo.area_vo import AreaVO
from base.com.vo.city_vo import CityVO


class AreaDAO:
    def insert_area(self, area_vo):
        db.session.add(area_vo)
        db.session.commit()

    def view_area(self):
        area_vo_list = db.session.query(AreaVO, CityVO).join(CityVO, AreaVO.area_city_id == CityVO.city_id).all()
        return area_vo_list

    def delete_area(self, area_id):
        area_vo_list = AreaVO.query.get(area_id)
        db.session.delete(area_vo_list)
        db.session.commit()

    def edit_area(self, area_vo):
        area_vo_list = AreaVO.query.filter_by(area_id=area_vo.area_id).all()
        return area_vo_list

    def update_area(self, area_vo):
        db.session.merge(area_vo)
        db.session.commit()

    def view_ajax_area_city(self, area_vo):
        area_vo_list = AreaVO.query \
            .filter_by(area_city_id=area_vo.area_city_id).all()
        return area_vo_list

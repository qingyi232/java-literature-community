package com.literary.service;

import com.baomidou.mybatisplus.extension.service.IService;
import com.literary.common.PageResult;
import com.literary.dto.CircleDTO;
import com.literary.entity.Circle;
import com.literary.vo.CircleVO;

import java.util.List;

public interface CircleService extends IService<Circle> {
    
    Long create(CircleDTO dto);
    
    void update(Long id, CircleDTO dto);
    
    List<CircleVO> getList();
    
    CircleVO getDetail(Long id);
    
    void join(Long circleId);
    
    void quit(Long circleId);
    
    List<CircleVO> getMyCircles();
    
    PageResult<CircleVO> getHotCircles(Integer page, Integer size);
}

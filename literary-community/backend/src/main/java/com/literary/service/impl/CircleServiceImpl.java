package com.literary.service.impl;

import com.baomidou.mybatisplus.core.conditions.query.LambdaQueryWrapper;
import com.baomidou.mybatisplus.extension.plugins.pagination.Page;
import com.baomidou.mybatisplus.extension.service.impl.ServiceImpl;
import com.literary.common.PageResult;
import com.literary.dto.CircleDTO;
import com.literary.entity.Circle;
import com.literary.entity.UserCircle;
import com.literary.mapper.CircleMapper;
import com.literary.mapper.UserCircleMapper;
import com.literary.service.CircleService;
import com.literary.utils.UserContext;
import com.literary.vo.CircleVO;
import org.springframework.beans.BeanUtils;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import java.util.List;
import java.util.stream.Collectors;

@Service
public class CircleServiceImpl extends ServiceImpl<CircleMapper, Circle> implements CircleService {

    @Autowired
    private UserCircleMapper userCircleMapper;

    @Override
    @Transactional
    public Long create(CircleDTO dto) {
        Long userId = UserContext.getUserId();
        
        Circle circle = new Circle();
        BeanUtils.copyProperties(dto, circle);
        circle.setCreatorId(userId);
        circle.setMemberCount(1);
        circle.setArticleCount(0);
        circle.setStatus(1);
        save(circle);
        
        // 创建者自动加入圈子
        UserCircle userCircle = new UserCircle();
        userCircle.setUserId(userId);
        userCircle.setCircleId(circle.getId());
        userCircle.setRole(2);  // 创建者
        userCircleMapper.insert(userCircle);
        
        return circle.getId();
    }

    @Override
    public void update(Long id, CircleDTO dto) {
        Long userId = UserContext.getUserId();
        Circle circle = getById(id);
        
        if (circle == null || !circle.getCreatorId().equals(userId)) {
            throw new RuntimeException("无权操作");
        }
        
        BeanUtils.copyProperties(dto, circle);
        updateById(circle);
    }

    @Override
    public List<CircleVO> getList() {
        List<Circle> circles = lambdaQuery()
                .eq(Circle::getStatus, 1)
                .orderByDesc(Circle::getMemberCount)
                .list();
        
        return circles.stream()
                .map(this::convertToVO)
                .collect(Collectors.toList());
    }

    @Override
    public CircleVO getDetail(Long id) {
        Circle circle = getById(id);
        if (circle == null) {
            throw new RuntimeException("圈子不存在");
        }
        return convertToVO(circle);
    }

    @Override
    @Transactional
    public void join(Long circleId) {
        Long userId = UserContext.getUserId();
        
        if (isJoined(userId, circleId)) {
            throw new RuntimeException("已加入该圈子");
        }
        
        UserCircle userCircle = new UserCircle();
        userCircle.setUserId(userId);
        userCircle.setCircleId(circleId);
        userCircle.setRole(0);  // 普通成员
        userCircleMapper.insert(userCircle);
        
        lambdaUpdate().eq(Circle::getId, circleId)
                .setSql("member_count = member_count + 1").update();
    }

    @Override
    @Transactional
    public void quit(Long circleId) {
        Long userId = UserContext.getUserId();
        
        Circle circle = getById(circleId);
        if (circle.getCreatorId().equals(userId)) {
            throw new RuntimeException("创建者不能退出圈子");
        }
        
        userCircleMapper.delete(new LambdaQueryWrapper<UserCircle>()
                .eq(UserCircle::getUserId, userId)
                .eq(UserCircle::getCircleId, circleId));
        
        lambdaUpdate().eq(Circle::getId, circleId)
                .setSql("member_count = member_count - 1").update();
    }

    @Override
    public List<CircleVO> getMyCircles() {
        Long userId = UserContext.getUserId();
        
        List<UserCircle> userCircles = userCircleMapper.selectList(
                new LambdaQueryWrapper<UserCircle>().eq(UserCircle::getUserId, userId));
        
        if (userCircles.isEmpty()) {
            return List.of();
        }
        
        List<Long> circleIds = userCircles.stream()
                .map(UserCircle::getCircleId)
                .collect(Collectors.toList());
        
        return lambdaQuery().in(Circle::getId, circleIds).list()
                .stream()
                .map(this::convertToVO)
                .collect(Collectors.toList());
    }

    @Override
    public PageResult<CircleVO> getHotCircles(Integer pageNum, Integer size) {
        Page<Circle> page = new Page<>(pageNum, size);
        
        lambdaQuery()
                .eq(Circle::getStatus, 1)
                .orderByDesc(Circle::getMemberCount)
                .page(page);
        
        List<CircleVO> records = page.getRecords().stream()
                .map(this::convertToVO)
                .collect(Collectors.toList());
        
        return PageResult.of(page.getTotal(), page.getPages(), page.getCurrent(), page.getSize(), records);
    }

    private CircleVO convertToVO(Circle circle) {
        CircleVO vo = new CircleVO();
        BeanUtils.copyProperties(circle, vo);
        
        Long userId = UserContext.getUserId();
        if (userId != null) {
            vo.setIsJoined(isJoined(userId, circle.getId()));
        } else {
            vo.setIsJoined(false);
        }
        
        return vo;
    }

    private boolean isJoined(Long userId, Long circleId) {
        return userCircleMapper.selectCount(new LambdaQueryWrapper<UserCircle>()
                .eq(UserCircle::getUserId, userId)
                .eq(UserCircle::getCircleId, circleId)) > 0;
    }
}

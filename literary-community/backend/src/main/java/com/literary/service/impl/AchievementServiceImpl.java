package com.literary.service.impl;

import com.baomidou.mybatisplus.core.conditions.query.LambdaQueryWrapper;
import com.baomidou.mybatisplus.extension.service.impl.ServiceImpl;
import com.literary.entity.*;
import com.literary.mapper.*;
import com.literary.service.AchievementService;
import com.literary.utils.UserContext;
import com.literary.vo.AchievementVO;
import com.literary.vo.SignVO;
import org.springframework.beans.BeanUtils;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import java.time.LocalDate;
import java.util.List;
import java.util.Map;
import java.util.stream.Collectors;

@Service
public class AchievementServiceImpl extends ServiceImpl<AchievementMapper, Achievement> implements AchievementService {

    @Autowired
    private UserAchievementMapper userAchievementMapper;
    @Autowired
    private UserMapper userMapper;
    @Autowired
    private UserSignMapper userSignMapper;

    @Override
    public List<AchievementVO> getAllAchievements() {
        Long userId = UserContext.getUserId();
        List<Achievement> achievements = list();
        
        Map<Long, UserAchievement> userAchievementMap = getUserAchievementMap(userId);
        User user = userMapper.selectById(userId);
        
        return achievements.stream()
                .map(a -> convertToVO(a, userAchievementMap.get(a.getId()), user))
                .collect(Collectors.toList());
    }

    @Override
    public List<AchievementVO> getUserAchievements(Long userId) {
        Map<Long, UserAchievement> userAchievementMap = getUserAchievementMap(userId);
        User user = userMapper.selectById(userId);
        
        List<Long> achievedIds = userAchievementMap.keySet().stream().collect(Collectors.toList());
        if (achievedIds.isEmpty()) {
            return List.of();
        }
        
        return lambdaQuery().in(Achievement::getId, achievedIds).list()
                .stream()
                .map(a -> convertToVO(a, userAchievementMap.get(a.getId()), user))
                .collect(Collectors.toList());
    }

    @Override
    @Transactional
    public void checkAndGrantAchievements(Long userId) {
        User user = userMapper.selectById(userId);
        if (user == null) return;
        
        List<Achievement> achievements = list();
        Map<Long, UserAchievement> userAchievementMap = getUserAchievementMap(userId);
        
        for (Achievement achievement : achievements) {
            if (userAchievementMap.containsKey(achievement.getId())) {
                continue;
            }
            
            int currentValue = getCurrentValue(user, achievement.getType(), userId);
            if (currentValue >= achievement.getThreshold()) {
                UserAchievement ua = new UserAchievement();
                ua.setUserId(userId);
                ua.setAchievementId(achievement.getId());
                userAchievementMapper.insert(ua);
            }
        }
    }

    @Override
    @Transactional
    public SignVO sign() {
        Long userId = UserContext.getUserId();
        LocalDate today = LocalDate.now();
        
        UserSign lastSign = userSignMapper.selectOne(new LambdaQueryWrapper<UserSign>()
                .eq(UserSign::getUserId, userId)
                .orderByDesc(UserSign::getSignDate)
                .last("LIMIT 1"));
        
        if (lastSign != null && lastSign.getSignDate().equals(today)) {
            throw new RuntimeException("今日已签到");
        }
        
        UserSign sign = new UserSign();
        sign.setUserId(userId);
        sign.setSignDate(today);
        
        if (lastSign != null && lastSign.getSignDate().equals(today.minusDays(1))) {
            sign.setContinuousDays(lastSign.getContinuousDays() + 1);
            sign.setTotalDays(lastSign.getTotalDays() + 1);
        } else {
            sign.setContinuousDays(1);
            sign.setTotalDays(lastSign != null ? lastSign.getTotalDays() + 1 : 1);
        }
        
        userSignMapper.insert(sign);
        
        checkAndGrantAchievements(userId);
        
        SignVO vo = new SignVO();
        vo.setIsSignedToday(true);
        vo.setContinuousDays(sign.getContinuousDays());
        vo.setTotalDays(sign.getTotalDays());
        vo.setLastSignDate(today);
        return vo;
    }

    @Override
    public SignVO getSignInfo() {
        Long userId = UserContext.getUserId();
        LocalDate today = LocalDate.now();
        
        UserSign lastSign = userSignMapper.selectOne(new LambdaQueryWrapper<UserSign>()
                .eq(UserSign::getUserId, userId)
                .orderByDesc(UserSign::getSignDate)
                .last("LIMIT 1"));
        
        SignVO vo = new SignVO();
        if (lastSign == null) {
            vo.setIsSignedToday(false);
            vo.setContinuousDays(0);
            vo.setTotalDays(0);
        } else {
            vo.setIsSignedToday(lastSign.getSignDate().equals(today));
            vo.setContinuousDays(lastSign.getContinuousDays());
            vo.setTotalDays(lastSign.getTotalDays());
            vo.setLastSignDate(lastSign.getSignDate());
        }
        return vo;
    }

    private Map<Long, UserAchievement> getUserAchievementMap(Long userId) {
        return userAchievementMapper.selectList(new LambdaQueryWrapper<UserAchievement>()
                .eq(UserAchievement::getUserId, userId))
                .stream()
                .collect(Collectors.toMap(UserAchievement::getAchievementId, ua -> ua));
    }

    private int getCurrentValue(User user, Integer type, Long userId) {
        switch (type) {
            case 1: return user.getArticleCount();
            case 2: return user.getLikeCount();
            case 3: return user.getFansCount();
            case 5:
                UserSign sign = userSignMapper.selectOne(new LambdaQueryWrapper<UserSign>()
                        .eq(UserSign::getUserId, userId)
                        .orderByDesc(UserSign::getSignDate)
                        .last("LIMIT 1"));
                return sign != null ? sign.getTotalDays() : 0;
            default: return 0;
        }
    }

    private AchievementVO convertToVO(Achievement achievement, UserAchievement ua, User user) {
        AchievementVO vo = new AchievementVO();
        BeanUtils.copyProperties(achievement, vo);
        vo.setIsAchieved(ua != null);
        if (ua != null) {
            vo.setAchievedTime(ua.getCreateTime());
        }
        vo.setProgress(getCurrentValue(user, achievement.getType(), user.getId()));
        return vo;
    }
}

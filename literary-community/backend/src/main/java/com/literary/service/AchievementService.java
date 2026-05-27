package com.literary.service;

import com.baomidou.mybatisplus.extension.service.IService;
import com.literary.entity.Achievement;
import com.literary.vo.AchievementVO;
import com.literary.vo.SignVO;

import java.util.List;

public interface AchievementService extends IService<Achievement> {
    
    List<AchievementVO> getAllAchievements();
    
    List<AchievementVO> getUserAchievements(Long userId);
    
    void checkAndGrantAchievements(Long userId);
    
    SignVO sign();
    
    SignVO getSignInfo();
}

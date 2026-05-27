package com.literary.service;

import com.baomidou.mybatisplus.extension.service.IService;
import com.literary.dto.LoginDTO;
import com.literary.dto.RegisterDTO;
import com.literary.dto.UserUpdateDTO;
import com.literary.entity.User;
import com.literary.vo.UserVO;

import java.util.List;

public interface UserService extends IService<User> {
    
    String register(RegisterDTO dto);
    
    String login(LoginDTO dto);
    
    UserVO getUserInfo(Long userId);
    
    void updateUserInfo(UserUpdateDTO dto);
    
    void follow(Long followUserId);
    
    void unfollow(Long followUserId);
    
    boolean isFollowed(Long userId, Long followUserId);
    
    List<UserVO> getFollowList(Long userId);
    
    List<UserVO> getFansList(Long userId);
}

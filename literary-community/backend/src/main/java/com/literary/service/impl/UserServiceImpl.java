package com.literary.service.impl;

import cn.hutool.crypto.digest.DigestUtil;
import com.baomidou.mybatisplus.core.conditions.query.LambdaQueryWrapper;
import com.baomidou.mybatisplus.extension.service.impl.ServiceImpl;
import com.literary.common.Constants;
import com.literary.dto.LoginDTO;
import com.literary.dto.RegisterDTO;
import com.literary.dto.UserUpdateDTO;
import com.literary.entity.User;
import com.literary.entity.UserFollow;
import com.literary.mapper.UserFollowMapper;
import com.literary.mapper.UserMapper;
import com.literary.service.NotificationService;
import com.literary.service.UserService;
import com.literary.utils.JwtUtil;
import com.literary.utils.UserContext;
import com.literary.vo.UserVO;
import org.springframework.beans.BeanUtils;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;
import org.springframework.util.StringUtils;

import java.util.List;
import java.util.stream.Collectors;

@Service
public class UserServiceImpl extends ServiceImpl<UserMapper, User> implements UserService {

    @Autowired
    private JwtUtil jwtUtil;
    
    @Autowired
    private UserFollowMapper userFollowMapper;
    
    @Autowired
    private NotificationService notificationService;

    @Override
    public String register(RegisterDTO dto) {
        // 检查用户名是否存在
        Long count = lambdaQuery().eq(User::getUsername, dto.getUsername()).count();
        if (count > 0) {
            throw new RuntimeException("用户名已存在");
        }
        
        User user = new User();
        user.setUsername(dto.getUsername());
        user.setPassword(DigestUtil.md5Hex(dto.getPassword()));
        user.setNickname(dto.getNickname());
        user.setEmail(dto.getEmail());
        user.setPhone(dto.getPhone());
        user.setAvatar("/uploads/default-avatar.png");
        user.setStatus(Constants.USER_STATUS_NORMAL);
        user.setFollowCount(0);
        user.setFansCount(0);
        user.setArticleCount(0);
        user.setLikeCount(0);
        save(user);
        
        return jwtUtil.generateToken(user.getId(), user.getUsername());
    }

    @Override
    public String login(LoginDTO dto) {
        User user = lambdaQuery()
                .eq(User::getUsername, dto.getUsername())
                .one();
        
        if (user == null) {
            throw new RuntimeException("用户不存在");
        }
        
        if (!user.getPassword().equals(DigestUtil.md5Hex(dto.getPassword()))) {
            throw new RuntimeException("密码错误");
        }
        
        if (user.getStatus() == Constants.USER_STATUS_DISABLED) {
            throw new RuntimeException("账号已被禁用");
        }
        
        return jwtUtil.generateToken(user.getId(), user.getUsername());
    }

    @Override
    public UserVO getUserInfo(Long userId) {
        User user = getById(userId);
        if (user == null) {
            throw new RuntimeException("用户不存在");
        }
        
        UserVO vo = new UserVO();
        BeanUtils.copyProperties(user, vo);
        
        // 判断是否已关注
        Long currentUserId = UserContext.getUserId();
        if (currentUserId != null && !currentUserId.equals(userId)) {
            vo.setIsFollowed(isFollowed(currentUserId, userId));
        } else {
            vo.setIsFollowed(false);
        }
        
        return vo;
    }

    @Override
    public void updateUserInfo(UserUpdateDTO dto) {
        Long userId = UserContext.getUserId();
        User user = getById(userId);
        
        if (StringUtils.hasText(dto.getNickname())) {
            user.setNickname(dto.getNickname());
        }
        if (StringUtils.hasText(dto.getAvatar())) {
            user.setAvatar(dto.getAvatar());
        }
        if (StringUtils.hasText(dto.getEmail())) {
            user.setEmail(dto.getEmail());
        }
        if (StringUtils.hasText(dto.getPhone())) {
            user.setPhone(dto.getPhone());
        }
        if (StringUtils.hasText(dto.getGender())) {
            user.setGender(dto.getGender());
        }
        if (StringUtils.hasText(dto.getBio())) {
            user.setBio(dto.getBio());
        }
        
        // 修改密码
        if (StringUtils.hasText(dto.getNewPassword())) {
            if (!StringUtils.hasText(dto.getOldPassword())) {
                throw new RuntimeException("请输入原密码");
            }
            if (!user.getPassword().equals(DigestUtil.md5Hex(dto.getOldPassword()))) {
                throw new RuntimeException("原密码错误");
            }
            user.setPassword(DigestUtil.md5Hex(dto.getNewPassword()));
        }
        
        updateById(user);
    }

    @Override
    @Transactional
    public void follow(Long followUserId) {
        Long userId = UserContext.getUserId();
        if (userId.equals(followUserId)) {
            throw new RuntimeException("不能关注自己");
        }
        
        // 检查是否已关注
        if (isFollowed(userId, followUserId)) {
            throw new RuntimeException("已关注该用户");
        }
        
        UserFollow follow = new UserFollow();
        follow.setUserId(userId);
        follow.setFollowUserId(followUserId);
        userFollowMapper.insert(follow);
        
        // 更新关注数和粉丝数
        lambdaUpdate().eq(User::getId, userId)
                .setSql("follow_count = follow_count + 1").update();
        lambdaUpdate().eq(User::getId, followUserId)
                .setSql("fans_count = fans_count + 1").update();
        
        // 发送通知
        notificationService.send(followUserId, userId, null, Constants.NOTIFY_FOLLOW, "关注了你");
    }

    @Override
    @Transactional
    public void unfollow(Long followUserId) {
        Long userId = UserContext.getUserId();
        
        userFollowMapper.delete(new LambdaQueryWrapper<UserFollow>()
                .eq(UserFollow::getUserId, userId)
                .eq(UserFollow::getFollowUserId, followUserId));
        
        // 更新关注数和粉丝数
        lambdaUpdate().eq(User::getId, userId)
                .setSql("follow_count = follow_count - 1").update();
        lambdaUpdate().eq(User::getId, followUserId)
                .setSql("fans_count = fans_count - 1").update();
    }

    @Override
    public boolean isFollowed(Long userId, Long followUserId) {
        return userFollowMapper.selectCount(new LambdaQueryWrapper<UserFollow>()
                .eq(UserFollow::getUserId, userId)
                .eq(UserFollow::getFollowUserId, followUserId)) > 0;
    }

    @Override
    public List<UserVO> getFollowList(Long userId) {
        List<UserFollow> follows = userFollowMapper.selectList(
                new LambdaQueryWrapper<UserFollow>().eq(UserFollow::getUserId, userId));
        if (follows.isEmpty()) return List.of();
        
        Long currentUserId = UserContext.getUserId();
        return follows.stream().map(f -> {
            User user = getById(f.getFollowUserId());
            if (user == null) return null;
            UserVO vo = new UserVO();
            BeanUtils.copyProperties(user, vo);
            if (currentUserId != null) {
                vo.setIsFollowed(isFollowed(currentUserId, user.getId()));
            }
            return vo;
        }).filter(v -> v != null).collect(Collectors.toList());
    }

    @Override
    public List<UserVO> getFansList(Long userId) {
        List<UserFollow> fans = userFollowMapper.selectList(
                new LambdaQueryWrapper<UserFollow>().eq(UserFollow::getFollowUserId, userId));
        if (fans.isEmpty()) return List.of();
        
        Long currentUserId = UserContext.getUserId();
        return fans.stream().map(f -> {
            User user = getById(f.getUserId());
            if (user == null) return null;
            UserVO vo = new UserVO();
            BeanUtils.copyProperties(user, vo);
            if (currentUserId != null) {
                vo.setIsFollowed(isFollowed(currentUserId, user.getId()));
            }
            return vo;
        }).filter(v -> v != null).collect(Collectors.toList());
    }
}

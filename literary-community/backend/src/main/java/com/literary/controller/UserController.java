package com.literary.controller;

import com.literary.common.Result;
import com.literary.dto.LoginDTO;
import com.literary.dto.RegisterDTO;
import com.literary.dto.UserUpdateDTO;
import com.literary.service.UserService;
import com.literary.utils.UserContext;
import com.literary.vo.UserVO;
import io.swagger.annotations.Api;
import io.swagger.annotations.ApiOperation;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.validation.annotation.Validated;
import org.springframework.web.bind.annotation.*;

@RestController
@RequestMapping("/user")
@Api(tags = "用户管理")
public class UserController {

    @Autowired
    private UserService userService;

    @PostMapping("/register")
    @ApiOperation("用户注册")
    public Result<String> register(@RequestBody @Validated RegisterDTO dto) {
        String token = userService.register(dto);
        return Result.success(token);
    }

    @PostMapping("/login")
    @ApiOperation("用户登录")
    public Result<String> login(@RequestBody @Validated LoginDTO dto) {
        String token = userService.login(dto);
        return Result.success(token);
    }

    @GetMapping("/info")
    @ApiOperation("获取当前用户信息")
    public Result<UserVO> getCurrentUserInfo() {
        Long userId = UserContext.getUserId();
        return Result.success(userService.getUserInfo(userId));
    }

    @GetMapping("/info/{userId}")
    @ApiOperation("获取指定用户信息")
    public Result<UserVO> getUserInfo(@PathVariable Long userId) {
        return Result.success(userService.getUserInfo(userId));
    }

    @PutMapping("/info")
    @ApiOperation("更新用户信息")
    public Result<Void> updateUserInfo(@RequestBody UserUpdateDTO dto) {
        userService.updateUserInfo(dto);
        return Result.success();
    }

    @PostMapping("/follow/{userId}")
    @ApiOperation("关注用户")
    public Result<Void> follow(@PathVariable Long userId) {
        userService.follow(userId);
        return Result.success();
    }

    @DeleteMapping("/follow/{userId}")
    @ApiOperation("取消关注")
    public Result<Void> unfollow(@PathVariable Long userId) {
        userService.unfollow(userId);
        return Result.success();
    }

    @GetMapping("/follow/list/{userId}")
    @ApiOperation("获取关注列表")
    public Result<java.util.List<UserVO>> getFollowList(@PathVariable Long userId) {
        return Result.success(userService.getFollowList(userId));
    }

    @GetMapping("/fans/list/{userId}")
    @ApiOperation("获取粉丝列表")
    public Result<java.util.List<UserVO>> getFansList(@PathVariable Long userId) {
        return Result.success(userService.getFansList(userId));
    }
}

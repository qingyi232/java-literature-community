package com.literary.controller;

import com.literary.common.Result;
import com.literary.service.AchievementService;
import com.literary.vo.AchievementVO;
import com.literary.vo.SignVO;
import io.swagger.annotations.Api;
import io.swagger.annotations.ApiOperation;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.web.bind.annotation.*;

import java.util.List;

@RestController
@RequestMapping("/achievement")
@Api(tags = "成就系统")
public class AchievementController {

    @Autowired
    private AchievementService achievementService;

    @GetMapping("/list")
    @ApiOperation("获取所有成就")
    public Result<List<AchievementVO>> getAllAchievements() {
        return Result.success(achievementService.getAllAchievements());
    }

    @GetMapping("/user/{userId}")
    @ApiOperation("获取用户成就")
    public Result<List<AchievementVO>> getUserAchievements(@PathVariable Long userId) {
        return Result.success(achievementService.getUserAchievements(userId));
    }

    @PostMapping("/sign")
    @ApiOperation("签到")
    public Result<SignVO> sign() {
        return Result.success(achievementService.sign());
    }

    @GetMapping("/sign/info")
    @ApiOperation("获取签到信息")
    public Result<SignVO> getSignInfo() {
        return Result.success(achievementService.getSignInfo());
    }
}

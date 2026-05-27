package com.literary.controller;

import com.literary.common.PageResult;
import com.literary.common.Result;
import com.literary.dto.CircleDTO;
import com.literary.service.CircleService;
import com.literary.vo.CircleVO;
import io.swagger.annotations.Api;
import io.swagger.annotations.ApiOperation;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.validation.annotation.Validated;
import org.springframework.web.bind.annotation.*;

import java.util.List;

@RestController
@RequestMapping("/circle")
@Api(tags = "圈子管理")
public class CircleController {

    @Autowired
    private CircleService circleService;

    @PostMapping
    @ApiOperation("创建圈子")
    public Result<Long> create(@RequestBody @Validated CircleDTO dto) {
        return Result.success(circleService.create(dto));
    }

    @PutMapping("/{id}")
    @ApiOperation("更新圈子")
    public Result<Void> update(@PathVariable Long id, @RequestBody @Validated CircleDTO dto) {
        circleService.update(id, dto);
        return Result.success();
    }

    @GetMapping("/list")
    @ApiOperation("获取圈子列表")
    public Result<List<CircleVO>> getList() {
        return Result.success(circleService.getList());
    }

    @GetMapping("/detail/{id}")
    @ApiOperation("获取圈子详情")
    public Result<CircleVO> getDetail(@PathVariable Long id) {
        return Result.success(circleService.getDetail(id));
    }

    @PostMapping("/join/{id}")
    @ApiOperation("加入圈子")
    public Result<Void> join(@PathVariable Long id) {
        circleService.join(id);
        return Result.success();
    }

    @DeleteMapping("/quit/{id}")
    @ApiOperation("退出圈子")
    public Result<Void> quit(@PathVariable Long id) {
        circleService.quit(id);
        return Result.success();
    }

    @GetMapping("/my")
    @ApiOperation("获取我的圈子")
    public Result<List<CircleVO>> getMyCircles() {
        return Result.success(circleService.getMyCircles());
    }

    @GetMapping("/hot")
    @ApiOperation("获取热门圈子")
    public Result<PageResult<CircleVO>> getHotCircles(
            @RequestParam(defaultValue = "1") Integer page,
            @RequestParam(defaultValue = "10") Integer size) {
        return Result.success(circleService.getHotCircles(page, size));
    }
}

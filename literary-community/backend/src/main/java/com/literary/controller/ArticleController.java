package com.literary.controller;

import com.literary.common.PageResult;
import com.literary.common.Result;
import com.literary.dto.ArticleDTO;
import com.literary.dto.ArticleQueryDTO;
import com.literary.service.ArticleService;
import com.literary.vo.ArticleDetailVO;
import com.literary.vo.ArticleVO;
import io.swagger.annotations.Api;
import io.swagger.annotations.ApiOperation;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.validation.annotation.Validated;
import org.springframework.web.bind.annotation.*;

@RestController
@RequestMapping("/article")
@Api(tags = "文章管理")
public class ArticleController {

    @Autowired
    private ArticleService articleService;

    @PostMapping
    @ApiOperation("发布文章")
    public Result<Long> publish(@RequestBody @Validated ArticleDTO dto) {
        return Result.success(articleService.publish(dto));
    }

    @PutMapping("/{id}")
    @ApiOperation("更新文章")
    public Result<Void> update(@PathVariable Long id, @RequestBody @Validated ArticleDTO dto) {
        articleService.update(id, dto);
        return Result.success();
    }

    @DeleteMapping("/{id}")
    @ApiOperation("删除文章")
    public Result<Void> delete(@PathVariable Long id) {
        articleService.delete(id);
        return Result.success();
    }

    @GetMapping("/detail/{id}")
    @ApiOperation("获取文章详情")
    public Result<ArticleDetailVO> getDetail(@PathVariable Long id) {
        return Result.success(articleService.getDetail(id));
    }

    @GetMapping("/list")
    @ApiOperation("获取文章列表")
    public Result<PageResult<ArticleVO>> getList(ArticleQueryDTO query) {
        return Result.success(articleService.getList(query));
    }

    @GetMapping("/user/{userId}")
    @ApiOperation("获取用户文章")
    public Result<PageResult<ArticleVO>> getUserArticles(
            @PathVariable Long userId,
            @RequestParam(defaultValue = "1") Integer page,
            @RequestParam(defaultValue = "10") Integer size) {
        return Result.success(articleService.getUserArticles(userId, page, size));
    }

    @PostMapping("/like/{id}")
    @ApiOperation("点赞文章")
    public Result<Void> like(@PathVariable Long id) {
        articleService.like(id);
        return Result.success();
    }

    @DeleteMapping("/like/{id}")
    @ApiOperation("取消点赞")
    public Result<Void> unlike(@PathVariable Long id) {
        articleService.unlike(id);
        return Result.success();
    }

    @PostMapping("/collect/{id}")
    @ApiOperation("收藏文章")
    public Result<Void> collect(@PathVariable Long id) {
        articleService.collect(id);
        return Result.success();
    }

    @DeleteMapping("/collect/{id}")
    @ApiOperation("取消收藏")
    public Result<Void> uncollect(@PathVariable Long id) {
        articleService.uncollect(id);
        return Result.success();
    }

    @GetMapping("/collections")
    @ApiOperation("获取收藏列表")
    public Result<PageResult<ArticleVO>> getCollections(
            @RequestParam(defaultValue = "1") Integer page,
            @RequestParam(defaultValue = "10") Integer size) {
        return Result.success(articleService.getCollections(page, size));
    }
}

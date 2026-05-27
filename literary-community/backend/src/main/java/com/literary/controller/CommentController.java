package com.literary.controller;

import com.literary.common.PageResult;
import com.literary.common.Result;
import com.literary.dto.CommentDTO;
import com.literary.service.CommentService;
import com.literary.vo.CommentVO;
import io.swagger.annotations.Api;
import io.swagger.annotations.ApiOperation;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.validation.annotation.Validated;
import org.springframework.web.bind.annotation.*;

@RestController
@RequestMapping("/comment")
@Api(tags = "评论管理")
public class CommentController {

    @Autowired
    private CommentService commentService;

    @PostMapping
    @ApiOperation("发表评论")
    public Result<Long> add(@RequestBody @Validated CommentDTO dto) {
        return Result.success(commentService.add(dto));
    }

    @DeleteMapping("/{id}")
    @ApiOperation("删除评论")
    public Result<Void> delete(@PathVariable Long id) {
        commentService.delete(id);
        return Result.success();
    }

    @GetMapping("/article/{articleId}")
    @ApiOperation("获取文章评论")
    public Result<PageResult<CommentVO>> getArticleComments(
            @PathVariable Long articleId,
            @RequestParam(defaultValue = "1") Integer page,
            @RequestParam(defaultValue = "10") Integer size) {
        return Result.success(commentService.getArticleComments(articleId, page, size));
    }

    @PostMapping("/like/{id}")
    @ApiOperation("点赞评论")
    public Result<Void> like(@PathVariable Long id) {
        commentService.like(id);
        return Result.success();
    }

    @DeleteMapping("/like/{id}")
    @ApiOperation("取消点赞评论")
    public Result<Void> unlike(@PathVariable Long id) {
        commentService.unlike(id);
        return Result.success();
    }
}

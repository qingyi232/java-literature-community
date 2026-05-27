package com.literary.controller;

import com.literary.common.Result;
import com.literary.service.RecommendService;
import com.literary.vo.ArticleVO;
import io.swagger.annotations.Api;
import io.swagger.annotations.ApiOperation;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.web.bind.annotation.*;

import java.util.List;

@RestController
@RequestMapping("/recommend")
@Api(tags = "推荐系统")
public class RecommendController {

    @Autowired
    private RecommendService recommendService;

    @GetMapping("/hot")
    @ApiOperation("获取热门文章")
    public Result<List<ArticleVO>> getHotArticles(
            @RequestParam(defaultValue = "10") Integer limit) {
        return Result.success(recommendService.getHotArticles(limit));
    }

    @GetMapping("/articles")
    @ApiOperation("获取推荐文章")
    public Result<List<ArticleVO>> getRecommendArticles(
            @RequestParam(defaultValue = "10") Integer limit) {
        return Result.success(recommendService.getRecommendArticles(limit));
    }

    @GetMapping("/similar/{articleId}")
    @ApiOperation("获取相似文章")
    public Result<List<ArticleVO>> getSimilarArticles(
            @PathVariable Long articleId,
            @RequestParam(defaultValue = "5") Integer limit) {
        return Result.success(recommendService.getSimilarArticles(articleId, limit));
    }
}

package com.literary.controller;

import com.literary.common.PageResult;
import com.literary.common.Result;
import com.literary.dto.AdminLoginDTO;
import com.literary.entity.Category;
import com.literary.service.AdminService;
import com.literary.service.CategoryService;
import com.literary.service.ReportService;
import com.literary.vo.*;
import io.swagger.annotations.Api;
import io.swagger.annotations.ApiOperation;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.validation.annotation.Validated;
import org.springframework.web.bind.annotation.*;

@RestController
@RequestMapping("/admin")
@Api(tags = "管理后台")
public class AdminController {

    @Autowired
    private AdminService adminService;

    @Autowired
    private CategoryService categoryService;

    @Autowired
    private ReportService reportService;

    @PostMapping("/login")
    @ApiOperation("管理员登录")
    public Result<String> login(@RequestBody @Validated AdminLoginDTO dto) {
        return Result.success(adminService.login(dto));
    }

    @GetMapping("/info")
    @ApiOperation("获取管理员信息")
    public Result<AdminVO> getAdminInfo() {
        return Result.success(adminService.getAdminInfo());
    }

    @GetMapping("/dashboard")
    @ApiOperation("获取仪表盘数据")
    public Result<DashboardVO> getDashboard() {
        return Result.success(adminService.getDashboard());
    }

    @GetMapping("/user/list")
    @ApiOperation("获取用户列表")
    public Result<PageResult<UserVO>> getUserList(
            @RequestParam(defaultValue = "1") Integer page,
            @RequestParam(defaultValue = "10") Integer size,
            @RequestParam(required = false) String keyword,
            @RequestParam(required = false) Integer status) {
        return Result.success(adminService.getUserList(page, size, keyword, status));
    }

    @PutMapping("/user/{userId}/status")
    @ApiOperation("更新用户状态")
    public Result<Void> updateUserStatus(@PathVariable Long userId, @RequestParam Integer status) {
        adminService.updateUserStatus(userId, status);
        return Result.success();
    }

    @GetMapping("/article/list")
    @ApiOperation("获取文章列表")
    public Result<PageResult<ArticleVO>> getArticleList(
            @RequestParam(defaultValue = "1") Integer page,
            @RequestParam(defaultValue = "10") Integer size,
            @RequestParam(required = false) String keyword,
            @RequestParam(required = false) Integer status) {
        return Result.success(adminService.getArticleList(page, size, keyword, status));
    }

    @PutMapping("/article/{articleId}/status")
    @ApiOperation("更新文章状态")
    public Result<Void> updateArticleStatus(@PathVariable Long articleId, @RequestParam Integer status) {
        adminService.updateArticleStatus(articleId, status);
        return Result.success();
    }

    @DeleteMapping("/article/{articleId}")
    @ApiOperation("删除文章")
    public Result<Void> deleteArticle(@PathVariable Long articleId) {
        adminService.deleteArticle(articleId);
        return Result.success();
    }

    @GetMapping("/comment/list")
    @ApiOperation("获取评论列表")
    public Result<PageResult<CommentVO>> getCommentList(
            @RequestParam(defaultValue = "1") Integer page,
            @RequestParam(defaultValue = "10") Integer size) {
        return Result.success(adminService.getCommentList(page, size));
    }

    @DeleteMapping("/comment/{commentId}")
    @ApiOperation("删除评论")
    public Result<Void> deleteComment(@PathVariable Long commentId) {
        adminService.deleteComment(commentId);
        return Result.success();
    }

    @GetMapping("/circle/list")
    @ApiOperation("获取圈子列表")
    public Result<PageResult<CircleVO>> getCircleList(
            @RequestParam(defaultValue = "1") Integer page,
            @RequestParam(defaultValue = "10") Integer size) {
        return Result.success(adminService.getCircleList(page, size));
    }

    @PutMapping("/circle/{circleId}/status")
    @ApiOperation("更新圈子状态")
    public Result<Void> updateCircleStatus(@PathVariable Long circleId, @RequestParam Integer status) {
        adminService.updateCircleStatus(circleId, status);
        return Result.success();
    }

    @GetMapping("/category/list")
    @ApiOperation("获取分类列表（分页）")
    public Result<PageResult<Category>> getCategoryList(
            @RequestParam(defaultValue = "1") Integer page,
            @RequestParam(defaultValue = "10") Integer size) {
        return Result.success(categoryService.getPageList(page, size));
    }

    @PostMapping("/category")
    @ApiOperation("添加分类")
    public Result<Void> addCategory(@RequestBody Category category) {
        categoryService.addCategory(category);
        return Result.success();
    }

    @PutMapping("/category/{id}")
    @ApiOperation("更新分类")
    public Result<Void> updateCategory(@PathVariable Long id, @RequestBody Category category) {
        category.setId(id);
        categoryService.updateCategory(category);
        return Result.success();
    }

    @DeleteMapping("/category/{id}")
    @ApiOperation("删除分类")
    public Result<Void> deleteCategory(@PathVariable Long id) {
        categoryService.deleteCategory(id);
        return Result.success();
    }

    @GetMapping("/stats/overview")
    @ApiOperation("获取统计概览数据")
    public Result<DashboardVO> getStatsOverview() {
        return Result.success(adminService.getDashboard());
    }

    @GetMapping("/stats/trend")
    @ApiOperation("获取趋势数据")
    public Result<?> getStatsTrend(@RequestParam(defaultValue = "7") Integer days) {
        return Result.success(adminService.getStatsTrend(days));
    }

    @GetMapping("/stats/category")
    @ApiOperation("获取分类统计")
    public Result<?> getCategoryStats() {
        return Result.success(adminService.getCategoryStats());
    }

    @GetMapping("/report/list")
    @ApiOperation("获取举报列表")
    public Result<PageResult<ReportVO>> getReportList(
            @RequestParam(defaultValue = "1") Integer page,
            @RequestParam(defaultValue = "10") Integer size,
            @RequestParam(required = false) Integer status) {
        return Result.success(reportService.getPageList(page, size, status));
    }

    @PutMapping("/report/{id}/handle")
    @ApiOperation("处理举报")
    public Result<Void> handleReport(
            @PathVariable Long id,
            @RequestParam Integer status,
            @RequestParam(required = false) String handleResult) {
        reportService.handle(id, status, handleResult);
        return Result.success();
    }
}

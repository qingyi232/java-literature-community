package com.literary.service;

import com.baomidou.mybatisplus.extension.service.IService;
import com.literary.common.PageResult;
import com.literary.dto.AdminLoginDTO;
import com.literary.entity.Admin;
import com.literary.vo.*;

public interface AdminService extends IService<Admin> {
    
    String login(AdminLoginDTO dto);
    
    AdminVO getAdminInfo();
    
    DashboardVO getDashboard();
    
    PageResult<UserVO> getUserList(Integer page, Integer size, String keyword, Integer status);
    
    void updateUserStatus(Long userId, Integer status);
    
    PageResult<ArticleVO> getArticleList(Integer page, Integer size, String keyword, Integer status);
    
    void updateArticleStatus(Long articleId, Integer status);
    
    void deleteArticle(Long articleId);
    
    PageResult<CommentVO> getCommentList(Integer page, Integer size);
    
    void deleteComment(Long commentId);
    
    PageResult<CircleVO> getCircleList(Integer page, Integer size);
    
    void updateCircleStatus(Long circleId, Integer status);

    Object getStatsTrend(Integer days);

    Object getCategoryStats();
}

package com.literary.service;

import com.baomidou.mybatisplus.extension.service.IService;
import com.literary.common.PageResult;
import com.literary.dto.CommentDTO;
import com.literary.entity.Comment;
import com.literary.vo.CommentVO;

public interface CommentService extends IService<Comment> {
    
    Long add(CommentDTO dto);
    
    void delete(Long id);
    
    PageResult<CommentVO> getArticleComments(Long articleId, Integer page, Integer size);
    
    void like(Long commentId);
    
    void unlike(Long commentId);
}

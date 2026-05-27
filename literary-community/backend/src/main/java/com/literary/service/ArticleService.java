package com.literary.service;

import com.baomidou.mybatisplus.extension.service.IService;
import com.literary.common.PageResult;
import com.literary.dto.ArticleDTO;
import com.literary.dto.ArticleQueryDTO;
import com.literary.entity.Article;
import com.literary.vo.ArticleDetailVO;
import com.literary.vo.ArticleVO;

public interface ArticleService extends IService<Article> {
    
    Long publish(ArticleDTO dto);
    
    void update(Long id, ArticleDTO dto);
    
    void delete(Long id);
    
    ArticleDetailVO getDetail(Long id);
    
    PageResult<ArticleVO> getList(ArticleQueryDTO query);
    
    PageResult<ArticleVO> getUserArticles(Long userId, Integer page, Integer size);
    
    void like(Long articleId);
    
    void unlike(Long articleId);
    
    void collect(Long articleId);
    
    void uncollect(Long articleId);
    
    PageResult<ArticleVO> getCollections(Integer page, Integer size);
}

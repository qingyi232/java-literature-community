package com.literary.service;

import com.literary.vo.ArticleVO;

import java.util.List;

public interface RecommendService {
    
    List<ArticleVO> getHotArticles(Integer limit);
    
    List<ArticleVO> getRecommendArticles(Integer limit);
    
    List<ArticleVO> getSimilarArticles(Long articleId, Integer limit);
    
    void updateHotScore(Long articleId);
}

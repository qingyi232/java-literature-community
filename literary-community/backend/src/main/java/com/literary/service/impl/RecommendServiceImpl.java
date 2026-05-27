package com.literary.service.impl;

import com.baomidou.mybatisplus.core.conditions.query.LambdaQueryWrapper;
import com.literary.common.Constants;
import com.literary.entity.Article;
import com.literary.entity.Circle;
import com.literary.entity.User;
import com.literary.mapper.ArticleMapper;
import com.literary.mapper.CircleMapper;
import com.literary.mapper.UserMapper;
import com.literary.service.RecommendService;
import com.literary.utils.UserContext;
import com.literary.vo.ArticleVO;
import org.springframework.beans.BeanUtils;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;
import org.springframework.util.StringUtils;

import java.util.ArrayList;
import java.util.List;
import java.util.stream.Collectors;

@Service
public class RecommendServiceImpl implements RecommendService {

    @Autowired
    private ArticleMapper articleMapper;
    @Autowired
    private UserMapper userMapper;
    @Autowired
    private CircleMapper circleMapper;

    @Override
    public List<ArticleVO> getHotArticles(Integer limit) {
        // 直接从数据库查询热门文章
        List<Article> articles = articleMapper.selectList(new LambdaQueryWrapper<Article>()
                .eq(Article::getStatus, Constants.ARTICLE_STATUS_PUBLISHED)
                .orderByDesc(Article::getLikeCount)
                .orderByDesc(Article::getViewCount)
                .last("LIMIT " + limit));
        
        return articles.stream()
                .map(this::convertToVO)
                .collect(Collectors.toList());
    }

    @Override
    public List<ArticleVO> getRecommendArticles(Integer limit) {
        Long userId = UserContext.getUserId();
        
        if (userId == null) {
            return getHotArticles(limit);
        }
        
        // 简单推荐：基于用户加入的圈子推荐文章
        List<Article> articles = articleMapper.selectList(new LambdaQueryWrapper<Article>()
                .eq(Article::getStatus, Constants.ARTICLE_STATUS_PUBLISHED)
                .ne(Article::getUserId, userId)
                .orderByDesc(Article::getCreateTime)
                .last("LIMIT " + limit));
        
        return articles.stream()
                .map(this::convertToVO)
                .collect(Collectors.toList());
    }

    @Override
    public List<ArticleVO> getSimilarArticles(Long articleId, Integer limit) {
        Article article = articleMapper.selectById(articleId);
        if (article == null) {
            return new ArrayList<>();
        }
        
        LambdaQueryWrapper<Article> wrapper = new LambdaQueryWrapper<>();
        wrapper.eq(Article::getStatus, Constants.ARTICLE_STATUS_PUBLISHED)
                .ne(Article::getId, articleId);
        
        // 同圈子的文章
        if (article.getCircleId() != null) {
            wrapper.eq(Article::getCircleId, article.getCircleId());
        }
        
        // 或者有相同标签的文章
        if (StringUtils.hasText(article.getTags())) {
            String[] tags = article.getTags().split(",");
            if (tags.length > 0) {
                wrapper.or(w -> {
                    for (String tag : tags) {
                        w.or().like(Article::getTags, tag.trim());
                    }
                });
            }
        }
        
        wrapper.orderByDesc(Article::getLikeCount)
                .last("LIMIT " + limit);
        
        return articleMapper.selectList(wrapper).stream()
                .map(this::convertToVO)
                .collect(Collectors.toList());
    }

    @Override
    public void updateHotScore(Long articleId) {
        // 暂不使用Redis，热度直接基于数据库字段计算
    }

    private ArticleVO convertToVO(Article article) {
        ArticleVO vo = new ArticleVO();
        BeanUtils.copyProperties(article, vo);
        
        User author = userMapper.selectById(article.getUserId());
        if (author != null) {
            vo.setAuthorName(author.getNickname());
            vo.setAuthorAvatar(author.getAvatar());
        }
        
        if (article.getCircleId() != null) {
            Circle circle = circleMapper.selectById(article.getCircleId());
            if (circle != null) {
                vo.setCircleName(circle.getName());
            }
        }
        
        return vo;
    }
}

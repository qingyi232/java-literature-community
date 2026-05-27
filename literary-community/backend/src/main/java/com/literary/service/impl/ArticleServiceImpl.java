package com.literary.service.impl;

import com.baomidou.mybatisplus.core.conditions.query.LambdaQueryWrapper;
import com.baomidou.mybatisplus.extension.plugins.pagination.Page;
import com.baomidou.mybatisplus.extension.service.impl.ServiceImpl;
import com.literary.common.Constants;
import com.literary.common.PageResult;
import com.literary.dto.ArticleDTO;
import com.literary.dto.ArticleQueryDTO;
import com.literary.entity.*;
import com.literary.mapper.*;
import com.literary.service.ArticleService;
import com.literary.service.NotificationService;
import com.literary.service.UserService;
import com.literary.utils.UserContext;
import com.literary.vo.ArticleDetailVO;
import com.literary.vo.ArticleVO;
import org.springframework.beans.BeanUtils;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;
import org.springframework.util.StringUtils;

import java.util.List;
import java.util.stream.Collectors;

@Service
public class ArticleServiceImpl extends ServiceImpl<ArticleMapper, Article> implements ArticleService {

    @Autowired
    private UserMapper userMapper;
    @Autowired
    private CircleMapper circleMapper;
    @Autowired
    private CategoryMapper categoryMapper;
    @Autowired
    private ArticleLikeMapper articleLikeMapper;
    @Autowired
    private ArticleCollectMapper articleCollectMapper;
    @Autowired
    private NotificationService notificationService;
    @Autowired
    private UserService userService;

    @Override
    @Transactional
    public Long publish(ArticleDTO dto) {
        Long userId = UserContext.getUserId();
        
        Article article = new Article();
        BeanUtils.copyProperties(dto, article);
        article.setUserId(userId);
        article.setViewCount(0);
        article.setLikeCount(0);
        article.setCommentCount(0);
        article.setCollectCount(0);
        article.setIsTop(0);
        if (dto.getStatus() == null) {
            article.setStatus(Constants.ARTICLE_STATUS_PUBLISHED);
        }
        save(article);
        
        // 更新用户文章数
        userService.lambdaUpdate().eq(User::getId, userId)
                .setSql("article_count = article_count + 1").update();
        
        // 更新圈子文章数
        if (dto.getCircleId() != null) {
            circleMapper.update(null, new com.baomidou.mybatisplus.core.conditions.update.LambdaUpdateWrapper<Circle>()
                    .eq(Circle::getId, dto.getCircleId())
                    .setSql("article_count = article_count + 1"));
        }
        
        return article.getId();
    }

    @Override
    public void update(Long id, ArticleDTO dto) {
        Long userId = UserContext.getUserId();
        Article article = getById(id);
        
        if (article == null || !article.getUserId().equals(userId)) {
            throw new RuntimeException("无权操作");
        }
        
        BeanUtils.copyProperties(dto, article);
        updateById(article);
    }

    @Override
    @Transactional
    public void delete(Long id) {
        Long userId = UserContext.getUserId();
        Article article = getById(id);
        
        if (article == null || !article.getUserId().equals(userId)) {
            throw new RuntimeException("无权操作");
        }
        
        removeById(id);
        
        // 更新用户文章数
        userService.lambdaUpdate().eq(User::getId, userId)
                .setSql("article_count = article_count - 1").update();
    }

    @Override
    public ArticleDetailVO getDetail(Long id) {
        Article article = getById(id);
        if (article == null) {
            throw new RuntimeException("文章不存在");
        }
        
        // 增加浏览量
        lambdaUpdate().eq(Article::getId, id)
                .setSql("view_count = view_count + 1").update();
        
        ArticleDetailVO vo = new ArticleDetailVO();
        BeanUtils.copyProperties(article, vo);
        
        // 作者信息
        User author = userMapper.selectById(article.getUserId());
        if (author != null) {
            vo.setAuthorName(author.getNickname());
            vo.setAuthorAvatar(author.getAvatar());
            vo.setAuthorBio(author.getBio());
            vo.setAuthorFansCount(author.getFansCount());
        }
        
        if (article.getCircleId() != null) {
            Circle circle = circleMapper.selectById(article.getCircleId());
            if (circle != null) {
                vo.setCircleName(circle.getName());
            }
        }

        if (article.getCategoryId() != null) {
            Category category = categoryMapper.selectById(article.getCategoryId());
            if (category != null) {
                vo.setCategoryName(category.getName());
            }
        }
        
        // 当前用户是否点赞、收藏、关注
        Long currentUserId = UserContext.getUserId();
        if (currentUserId != null) {
            vo.setIsLiked(isLiked(currentUserId, id));
            vo.setIsCollected(isCollected(currentUserId, id));
            vo.setIsFollowed(userService.isFollowed(currentUserId, article.getUserId()));
        } else {
            vo.setIsLiked(false);
            vo.setIsCollected(false);
            vo.setIsFollowed(false);
        }
        
        return vo;
    }

    @Override
    public PageResult<ArticleVO> getList(ArticleQueryDTO query) {
        Page<Article> page = new Page<>(query.getPage(), query.getSize());
        
        LambdaQueryWrapper<Article> wrapper = new LambdaQueryWrapper<>();
        wrapper.eq(Article::getStatus, Constants.ARTICLE_STATUS_PUBLISHED);
        
        if (query.getCircleId() != null) {
            wrapper.eq(Article::getCircleId, query.getCircleId());
        }
        if (query.getCategoryId() != null) {
            wrapper.eq(Article::getCategoryId, query.getCategoryId());
        }
        if (StringUtils.hasText(query.getKeyword())) {
            wrapper.and(w -> w.like(Article::getTitle, query.getKeyword())
                    .or().like(Article::getSummary, query.getKeyword()));
        }
        if (StringUtils.hasText(query.getTag())) {
            wrapper.like(Article::getTags, query.getTag());
        }
        
        // 排序
        if ("hot".equals(query.getOrderBy())) {
            wrapper.orderByDesc(Article::getLikeCount);
        } else {
            wrapper.orderByDesc(Article::getCreateTime);
        }
        
        page(page, wrapper);
        
        List<ArticleVO> records = page.getRecords().stream()
                .map(this::convertToVO)
                .collect(Collectors.toList());
        
        return PageResult.of(page.getTotal(), page.getPages(), page.getCurrent(), page.getSize(), records);
    }

    @Override
    public PageResult<ArticleVO> getUserArticles(Long userId, Integer pageNum, Integer size) {
        Page<Article> page = new Page<>(pageNum, size);
        
        lambdaQuery()
                .eq(Article::getUserId, userId)
                .eq(Article::getStatus, Constants.ARTICLE_STATUS_PUBLISHED)
                .orderByDesc(Article::getCreateTime)
                .page(page);
        
        List<ArticleVO> records = page.getRecords().stream()
                .map(this::convertToVO)
                .collect(Collectors.toList());
        
        return PageResult.of(page.getTotal(), page.getPages(), page.getCurrent(), page.getSize(), records);
    }

    @Override
    @Transactional
    public void like(Long articleId) {
        Long userId = UserContext.getUserId();
        
        if (isLiked(userId, articleId)) {
            throw new RuntimeException("已点赞");
        }
        
        ArticleLike like = new ArticleLike();
        like.setUserId(userId);
        like.setArticleId(articleId);
        articleLikeMapper.insert(like);
        
        // 更新文章点赞数
        lambdaUpdate().eq(Article::getId, articleId)
                .setSql("like_count = like_count + 1").update();
        
        // 更新作者获赞数
        Article article = getById(articleId);
        userService.lambdaUpdate().eq(User::getId, article.getUserId())
                .setSql("like_count = like_count + 1").update();
        
        // 发送通知
        if (!userId.equals(article.getUserId())) {
            notificationService.send(article.getUserId(), userId, articleId, 
                    Constants.NOTIFY_LIKE_ARTICLE, "赞了你的文章");
        }
    }

    @Override
    @Transactional
    public void unlike(Long articleId) {
        Long userId = UserContext.getUserId();
        
        articleLikeMapper.delete(new LambdaQueryWrapper<ArticleLike>()
                .eq(ArticleLike::getUserId, userId)
                .eq(ArticleLike::getArticleId, articleId));
        
        lambdaUpdate().eq(Article::getId, articleId)
                .setSql("like_count = like_count - 1").update();
        
        Article article = getById(articleId);
        userService.lambdaUpdate().eq(User::getId, article.getUserId())
                .setSql("like_count = like_count - 1").update();
    }

    @Override
    @Transactional
    public void collect(Long articleId) {
        Long userId = UserContext.getUserId();
        
        if (isCollected(userId, articleId)) {
            throw new RuntimeException("已收藏");
        }
        
        ArticleCollect collect = new ArticleCollect();
        collect.setUserId(userId);
        collect.setArticleId(articleId);
        articleCollectMapper.insert(collect);
        
        lambdaUpdate().eq(Article::getId, articleId)
                .setSql("collect_count = collect_count + 1").update();
        
        // 发送通知
        Article article = getById(articleId);
        if (!userId.equals(article.getUserId())) {
            notificationService.send(article.getUserId(), userId, articleId,
                    Constants.NOTIFY_COLLECT, "收藏了你的文章");
        }
    }

    @Override
    @Transactional
    public void uncollect(Long articleId) {
        Long userId = UserContext.getUserId();
        
        articleCollectMapper.delete(new LambdaQueryWrapper<ArticleCollect>()
                .eq(ArticleCollect::getUserId, userId)
                .eq(ArticleCollect::getArticleId, articleId));
        
        lambdaUpdate().eq(Article::getId, articleId)
                .setSql("collect_count = collect_count - 1").update();
    }

    @Override
    public PageResult<ArticleVO> getCollections(Integer pageNum, Integer size) {
        Long userId = UserContext.getUserId();
        Page<ArticleCollect> page = new Page<>(pageNum, size);
        
        Page<ArticleCollect> collectPage = articleCollectMapper.selectPage(page,
                new LambdaQueryWrapper<ArticleCollect>()
                        .eq(ArticleCollect::getUserId, userId)
                        .orderByDesc(ArticleCollect::getCreateTime));
        
        List<ArticleVO> records = collectPage.getRecords().stream()
                .map(c -> {
                    Article article = getById(c.getArticleId());
                    return article != null ? convertToVO(article) : null;
                })
                .filter(v -> v != null)
                .collect(Collectors.toList());
        
        return PageResult.of(collectPage.getTotal(), collectPage.getPages(), 
                collectPage.getCurrent(), collectPage.getSize(), records);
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

        if (article.getCategoryId() != null) {
            Category category = categoryMapper.selectById(article.getCategoryId());
            if (category != null) {
                vo.setCategoryName(category.getName());
            }
        }
        
        Long currentUserId = UserContext.getUserId();
        if (currentUserId != null) {
            vo.setIsLiked(isLiked(currentUserId, article.getId()));
            vo.setIsCollected(isCollected(currentUserId, article.getId()));
        } else {
            vo.setIsLiked(false);
            vo.setIsCollected(false);
        }
        
        return vo;
    }

    private boolean isLiked(Long userId, Long articleId) {
        return articleLikeMapper.selectCount(new LambdaQueryWrapper<ArticleLike>()
                .eq(ArticleLike::getUserId, userId)
                .eq(ArticleLike::getArticleId, articleId)) > 0;
    }

    private boolean isCollected(Long userId, Long articleId) {
        return articleCollectMapper.selectCount(new LambdaQueryWrapper<ArticleCollect>()
                .eq(ArticleCollect::getUserId, userId)
                .eq(ArticleCollect::getArticleId, articleId)) > 0;
    }
}

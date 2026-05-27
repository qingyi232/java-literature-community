package com.literary.service.impl;

import com.baomidou.mybatisplus.core.conditions.query.LambdaQueryWrapper;
import com.baomidou.mybatisplus.extension.plugins.pagination.Page;
import com.baomidou.mybatisplus.extension.service.impl.ServiceImpl;
import com.literary.common.Constants;
import com.literary.common.PageResult;
import com.literary.dto.CommentDTO;
import com.literary.entity.Article;
import com.literary.entity.Comment;
import com.literary.entity.User;
import com.literary.mapper.ArticleMapper;
import com.literary.mapper.CommentMapper;
import com.literary.mapper.UserMapper;
import com.literary.service.ArticleService;
import com.literary.service.CommentService;
import com.literary.service.NotificationService;
import com.literary.utils.UserContext;
import com.literary.vo.CommentVO;
import org.springframework.beans.BeanUtils;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import java.util.ArrayList;
import java.util.List;
import java.util.Map;
import java.util.stream.Collectors;

@Service
public class CommentServiceImpl extends ServiceImpl<CommentMapper, Comment> implements CommentService {

    @Autowired
    private UserMapper userMapper;
    @Autowired
    private ArticleMapper articleMapper;
    @Autowired
    private NotificationService notificationService;

    @Override
    @Transactional
    public Long add(CommentDTO dto) {
        Long userId = UserContext.getUserId();
        
        Comment comment = new Comment();
        comment.setArticleId(dto.getArticleId());
        comment.setUserId(userId);
        comment.setContent(dto.getContent());
        comment.setLikeCount(0);
        
        if (dto.getParentId() != null) {
            Comment parent = getById(dto.getParentId());
            if (parent != null) {
                comment.setParentId(dto.getParentId());
                comment.setReplyUserId(dto.getReplyUserId());
                // 设置根评论ID
                comment.setRootId(parent.getRootId() != null ? parent.getRootId() : parent.getId());
            }
        }
        
        save(comment);
        
        // 更新文章评论数
        articleMapper.update(null, new com.baomidou.mybatisplus.core.conditions.update.LambdaUpdateWrapper<Article>()
                .eq(Article::getId, dto.getArticleId())
                .setSql("comment_count = comment_count + 1"));
        
        // 发送通知
        Article article = articleMapper.selectById(dto.getArticleId());
        if (dto.getReplyUserId() != null && !userId.equals(dto.getReplyUserId())) {
            // 回复评论
            notificationService.send(dto.getReplyUserId(), userId, dto.getArticleId(),
                    Constants.NOTIFY_REPLY_COMMENT, "回复了你的评论");
        } else if (!userId.equals(article.getUserId())) {
            // 评论文章
            notificationService.send(article.getUserId(), userId, dto.getArticleId(),
                    Constants.NOTIFY_COMMENT_ARTICLE, "评论了你的文章");
        }
        
        return comment.getId();
    }

    @Override
    @Transactional
    public void delete(Long id) {
        Long userId = UserContext.getUserId();
        Comment comment = getById(id);
        
        if (comment == null || !comment.getUserId().equals(userId)) {
            throw new RuntimeException("无权操作");
        }
        
        removeById(id);
        
        // 删除子评论
        remove(new LambdaQueryWrapper<Comment>().eq(Comment::getRootId, id));
        
        // 更新文章评论数
        articleMapper.update(null, new com.baomidou.mybatisplus.core.conditions.update.LambdaUpdateWrapper<Article>()
                .eq(Article::getId, comment.getArticleId())
                .setSql("comment_count = comment_count - 1"));
    }

    @Override
    public PageResult<CommentVO> getArticleComments(Long articleId, Integer pageNum, Integer size) {
        Page<Comment> page = new Page<>(pageNum, size);
        lambdaQuery()
                .eq(Comment::getArticleId, articleId)
                .and(w -> w.isNull(Comment::getParentId).or().eq(Comment::getParentId, 0))
                .orderByDesc(Comment::getCreateTime)
                .page(page);
        
        List<CommentVO> records = page.getRecords().stream()
                .map(this::convertToVO)
                .collect(Collectors.toList());
        
        // 查询子评论
        if (!records.isEmpty()) {
            List<Long> rootIds = records.stream().map(CommentVO::getId).collect(Collectors.toList());
            List<Comment> children = lambdaQuery()
                    .in(Comment::getRootId, rootIds)
                    .orderByAsc(Comment::getCreateTime)
                    .list();
            
            Map<Long, List<CommentVO>> childrenMap = children.stream()
                    .map(this::convertToVO)
                    .collect(Collectors.groupingBy(c -> {
                        Comment comment = getById(c.getId());
                        return comment.getRootId();
                    }));
            
            records.forEach(r -> r.setChildren(childrenMap.getOrDefault(r.getId(), new ArrayList<>())));
        }
        
        return PageResult.of(page.getTotal(), page.getPages(), page.getCurrent(), page.getSize(), records);
    }

    @Override
    public void like(Long commentId) {
        lambdaUpdate().eq(Comment::getId, commentId)
                .setSql("like_count = like_count + 1").update();
    }

    @Override
    public void unlike(Long commentId) {
        lambdaUpdate().eq(Comment::getId, commentId)
                .setSql("like_count = like_count - 1").update();
    }

    private CommentVO convertToVO(Comment comment) {
        CommentVO vo = new CommentVO();
        BeanUtils.copyProperties(comment, vo);
        
        User user = userMapper.selectById(comment.getUserId());
        if (user != null) {
            vo.setUserName(user.getNickname());
            vo.setUserAvatar(user.getAvatar());
        }
        
        if (comment.getReplyUserId() != null) {
            User replyUser = userMapper.selectById(comment.getReplyUserId());
            if (replyUser != null) {
                vo.setReplyUserName(replyUser.getNickname());
            }
        }
        
        vo.setIsLiked(false);
        vo.setChildren(new ArrayList<>());
        
        return vo;
    }
}

package com.literary.service.impl;

import cn.hutool.crypto.digest.DigestUtil;
import com.baomidou.mybatisplus.core.conditions.query.LambdaQueryWrapper;
import com.baomidou.mybatisplus.extension.plugins.pagination.Page;
import com.baomidou.mybatisplus.extension.service.impl.ServiceImpl;
import com.literary.common.Constants;
import com.literary.common.PageResult;
import com.literary.dto.AdminLoginDTO;
import com.literary.entity.*;
import com.literary.mapper.*;
import com.literary.service.AdminService;
import com.literary.utils.JwtUtil;
import com.literary.utils.UserContext;
import com.literary.vo.*;
import org.springframework.beans.BeanUtils;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;
import org.springframework.util.StringUtils;

import java.time.LocalDate;
import java.time.LocalDateTime;
import java.time.LocalTime;
import java.util.*;
import java.util.stream.Collectors;

@Service
public class AdminServiceImpl extends ServiceImpl<AdminMapper, Admin> implements AdminService {

    @Autowired
    private JwtUtil jwtUtil;
    @Autowired
    private UserMapper userMapper;
    @Autowired
    private ArticleMapper articleMapper;
    @Autowired
    private CommentMapper commentMapper;
    @Autowired
    private CircleMapper circleMapper;
    @Autowired
    private CategoryMapper categoryMapper;

    @Override
    public String login(AdminLoginDTO dto) {
        Admin admin = lambdaQuery()
                .eq(Admin::getUsername, dto.getUsername())
                .one();
        
        if (admin == null) {
            throw new RuntimeException("管理员不存在");
        }
        
        if (!admin.getPassword().equals(DigestUtil.md5Hex(dto.getPassword()))) {
            throw new RuntimeException("密码错误");
        }
        
        if (admin.getStatus() != 1) {
            throw new RuntimeException("账号已被禁用");
        }
        
        return jwtUtil.generateToken(admin.getId(), "admin:" + admin.getUsername());
    }

    @Override
    public AdminVO getAdminInfo() {
        Long adminId = UserContext.getUserId();
        Admin admin = getById(adminId);
        AdminVO vo = new AdminVO();
        BeanUtils.copyProperties(admin, vo);
        return vo;
    }

    @Override
    public DashboardVO getDashboard() {
        DashboardVO vo = new DashboardVO();
        
        vo.setUserCount(userMapper.selectCount(null));
        vo.setArticleCount(articleMapper.selectCount(null));
        vo.setCommentCount(commentMapper.selectCount(null));
        vo.setCircleCount(circleMapper.selectCount(null));
        
        LocalDateTime todayStart = LocalDateTime.of(LocalDate.now(), LocalTime.MIN);
        
        vo.setTodayUserCount(userMapper.selectCount(new LambdaQueryWrapper<User>()
                .ge(User::getCreateTime, todayStart)));
        vo.setTodayArticleCount(articleMapper.selectCount(new LambdaQueryWrapper<Article>()
                .ge(Article::getCreateTime, todayStart)));
        vo.setTodayCommentCount(commentMapper.selectCount(new LambdaQueryWrapper<Comment>()
                .ge(Comment::getCreateTime, todayStart)));
        
        List<DashboardVO.StatItem> weeklyStats = new ArrayList<>();
        for (int i = 6; i >= 0; i--) {
            LocalDate date = LocalDate.now().minusDays(i);
            LocalDateTime start = LocalDateTime.of(date, LocalTime.MIN);
            LocalDateTime end = LocalDateTime.of(date, LocalTime.MAX);
            
            DashboardVO.StatItem item = new DashboardVO.StatItem();
            item.setDate(date.toString());
            item.setUserCount(userMapper.selectCount(new LambdaQueryWrapper<User>()
                    .between(User::getCreateTime, start, end)));
            item.setArticleCount(articleMapper.selectCount(new LambdaQueryWrapper<Article>()
                    .between(Article::getCreateTime, start, end)));
            weeklyStats.add(item);
        }
        vo.setWeeklyStats(weeklyStats);
        
        return vo;
    }

    @Override
    public PageResult<UserVO> getUserList(Integer pageNum, Integer size, String keyword, Integer status) {
        Page<User> page = new Page<>(pageNum, size);
        
        LambdaQueryWrapper<User> wrapper = new LambdaQueryWrapper<>();
        if (StringUtils.hasText(keyword)) {
            wrapper.and(w -> w.like(User::getUsername, keyword)
                    .or().like(User::getNickname, keyword));
        }
        if (status != null) {
            wrapper.eq(User::getStatus, status);
        }
        wrapper.orderByDesc(User::getCreateTime);
        
        userMapper.selectPage(page, wrapper);
        
        List<UserVO> records = page.getRecords().stream()
                .map(u -> {
                    UserVO vo = new UserVO();
                    BeanUtils.copyProperties(u, vo);
                    return vo;
                })
                .collect(Collectors.toList());
        
        return PageResult.of(page.getTotal(), page.getPages(), page.getCurrent(), page.getSize(), records);
    }

    @Override
    public void updateUserStatus(Long userId, Integer status) {
        User user = new User();
        user.setId(userId);
        user.setStatus(status);
        userMapper.updateById(user);
    }

    @Override
    public PageResult<ArticleVO> getArticleList(Integer pageNum, Integer size, String keyword, Integer status) {
        Page<Article> page = new Page<>(pageNum, size);
        
        LambdaQueryWrapper<Article> wrapper = new LambdaQueryWrapper<>();
        if (StringUtils.hasText(keyword)) {
            wrapper.like(Article::getTitle, keyword);
        }
        if (status != null) {
            wrapper.eq(Article::getStatus, status);
        }
        wrapper.orderByDesc(Article::getCreateTime);
        
        articleMapper.selectPage(page, wrapper);
        
        List<ArticleVO> records = page.getRecords().stream()
                .map(a -> {
                    ArticleVO vo = new ArticleVO();
                    BeanUtils.copyProperties(a, vo);
                    User author = userMapper.selectById(a.getUserId());
                    if (author != null) {
                        vo.setAuthorName(author.getNickname());
                    }
                    return vo;
                })
                .collect(Collectors.toList());
        
        return PageResult.of(page.getTotal(), page.getPages(), page.getCurrent(), page.getSize(), records);
    }

    @Override
    public void updateArticleStatus(Long articleId, Integer status) {
        Article article = new Article();
        article.setId(articleId);
        article.setStatus(status);
        articleMapper.updateById(article);
    }

    @Override
    public void deleteArticle(Long articleId) {
        articleMapper.deleteById(articleId);
    }

    @Override
    public PageResult<CommentVO> getCommentList(Integer pageNum, Integer size) {
        Page<Comment> page = new Page<>(pageNum, size);
        
        commentMapper.selectPage(page, new LambdaQueryWrapper<Comment>()
                .orderByDesc(Comment::getCreateTime));
        
        List<CommentVO> records = page.getRecords().stream()
                .map(c -> {
                    CommentVO vo = new CommentVO();
                    BeanUtils.copyProperties(c, vo);
                    User user = userMapper.selectById(c.getUserId());
                    if (user != null) {
                        vo.setUserName(user.getNickname());
                    }
                    return vo;
                })
                .collect(Collectors.toList());
        
        return PageResult.of(page.getTotal(), page.getPages(), page.getCurrent(), page.getSize(), records);
    }

    @Override
    public void deleteComment(Long commentId) {
        commentMapper.deleteById(commentId);
    }

    @Override
    public PageResult<CircleVO> getCircleList(Integer pageNum, Integer size) {
        Page<Circle> page = new Page<>(pageNum, size);
        
        circleMapper.selectPage(page, new LambdaQueryWrapper<Circle>()
                .orderByDesc(Circle::getCreateTime));
        
        List<CircleVO> records = page.getRecords().stream()
                .map(c -> {
                    CircleVO vo = new CircleVO();
                    BeanUtils.copyProperties(c, vo);
                    return vo;
                })
                .collect(Collectors.toList());
        
        return PageResult.of(page.getTotal(), page.getPages(), page.getCurrent(), page.getSize(), records);
    }

    @Override
    public void updateCircleStatus(Long circleId, Integer status) {
        Circle circle = new Circle();
        circle.setId(circleId);
        circle.setStatus(status);
        circleMapper.updateById(circle);
    }

    @Override
    public Object getStatsTrend(Integer days) {
        List<Map<String, Object>> trend = new ArrayList<>();
        for (int i = days - 1; i >= 0; i--) {
            LocalDate date = LocalDate.now().minusDays(i);
            LocalDateTime start = LocalDateTime.of(date, LocalTime.MIN);
            LocalDateTime end = LocalDateTime.of(date, LocalTime.MAX);

            Map<String, Object> item = new LinkedHashMap<>();
            item.put("date", date.toString());
            item.put("userCount", userMapper.selectCount(new LambdaQueryWrapper<User>()
                    .between(User::getCreateTime, start, end)));
            item.put("articleCount", articleMapper.selectCount(new LambdaQueryWrapper<Article>()
                    .between(Article::getCreateTime, start, end)));
            item.put("commentCount", commentMapper.selectCount(new LambdaQueryWrapper<Comment>()
                    .between(Comment::getCreateTime, start, end)));
            trend.add(item);
        }
        return trend;
    }

    @Override
    public Object getCategoryStats() {
        List<Category> categories = categoryMapper.selectList(
                new LambdaQueryWrapper<Category>().eq(Category::getStatus, 1));
        List<Map<String, Object>> stats = new ArrayList<>();
        for (Category cat : categories) {
            long count = articleMapper.selectCount(new LambdaQueryWrapper<Article>()
                    .eq(Article::getCategoryId, cat.getId())
                    .eq(Article::getStatus, 1));
            Map<String, Object> item = new LinkedHashMap<>();
            item.put("name", cat.getName());
            item.put("value", count);
            stats.add(item);
        }
        long uncategorized = articleMapper.selectCount(new LambdaQueryWrapper<Article>()
                .isNull(Article::getCategoryId)
                .eq(Article::getStatus, 1));
        if (uncategorized > 0) {
            Map<String, Object> item = new LinkedHashMap<>();
            item.put("name", "未分类");
            item.put("value", uncategorized);
            stats.add(item);
        }
        return stats;
    }
}

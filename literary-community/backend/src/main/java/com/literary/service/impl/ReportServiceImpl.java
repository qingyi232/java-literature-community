package com.literary.service.impl;

import com.baomidou.mybatisplus.core.conditions.query.LambdaQueryWrapper;
import com.baomidou.mybatisplus.extension.plugins.pagination.Page;
import com.baomidou.mybatisplus.extension.service.impl.ServiceImpl;
import com.literary.common.PageResult;
import com.literary.dto.ReportDTO;
import com.literary.entity.*;
import com.literary.mapper.*;
import com.literary.service.ReportService;
import com.literary.utils.UserContext;
import com.literary.vo.ReportVO;
import org.springframework.beans.BeanUtils;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;

import java.util.List;
import java.util.stream.Collectors;

@Service
public class ReportServiceImpl extends ServiceImpl<ReportMapper, Report> implements ReportService {

    @Autowired
    private UserMapper userMapper;
    @Autowired
    private ArticleMapper articleMapper;
    @Autowired
    private CommentMapper commentMapper;

    @Override
    public void submit(ReportDTO dto) {
        Long userId = UserContext.getUserId();

        long exists = lambdaQuery()
                .eq(Report::getUserId, userId)
                .eq(Report::getTargetType, dto.getTargetType())
                .eq(Report::getTargetId, dto.getTargetId())
                .eq(Report::getStatus, 0)
                .count();
        if (exists > 0) {
            throw new RuntimeException("您已举报过该内容，请等待处理");
        }

        Report report = new Report();
        BeanUtils.copyProperties(dto, report);
        report.setUserId(userId);
        report.setStatus(0);
        save(report);
    }

    @Override
    public PageResult<ReportVO> getPageList(Integer pageNum, Integer size, Integer status) {
        Page<Report> page = new Page<>(pageNum, size);
        LambdaQueryWrapper<Report> wrapper = new LambdaQueryWrapper<>();
        if (status != null) {
            wrapper.eq(Report::getStatus, status);
        }
        wrapper.orderByDesc(Report::getCreateTime);
        page(page, wrapper);

        List<ReportVO> records = page.getRecords().stream()
                .map(this::convertToVO)
                .collect(Collectors.toList());

        return PageResult.of(page.getTotal(), page.getPages(), page.getCurrent(), page.getSize(), records);
    }

    @Override
    public void handle(Long id, Integer status, String handleResult) {
        Report report = getById(id);
        if (report == null) {
            throw new RuntimeException("举报记录不存在");
        }
        report.setStatus(status);
        report.setHandleResult(handleResult);
        updateById(report);
    }

    private ReportVO convertToVO(Report report) {
        ReportVO vo = new ReportVO();
        BeanUtils.copyProperties(report, vo);

        User user = userMapper.selectById(report.getUserId());
        if (user != null) {
            vo.setUserName(user.getNickname());
        }

        if (report.getTargetType() == 1) {
            Article article = articleMapper.selectById(report.getTargetId());
            if (article != null) {
                vo.setTargetTitle(article.getTitle());
            }
        } else if (report.getTargetType() == 2) {
            Comment comment = commentMapper.selectById(report.getTargetId());
            if (comment != null) {
                String content = comment.getContent();
                vo.setTargetTitle(content.length() > 50 ? content.substring(0, 50) + "..." : content);
            }
        } else if (report.getTargetType() == 3) {
            User targetUser = userMapper.selectById(report.getTargetId());
            if (targetUser != null) {
                vo.setTargetTitle(targetUser.getNickname());
            }
        }

        return vo;
    }
}

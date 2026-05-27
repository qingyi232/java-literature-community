package com.literary.service.impl;

import com.baomidou.mybatisplus.extension.service.impl.ServiceImpl;
import com.literary.dto.DraftDTO;
import com.literary.entity.ArticleDraft;
import com.literary.entity.Circle;
import com.literary.mapper.ArticleDraftMapper;
import com.literary.mapper.CircleMapper;
import com.literary.service.DraftService;
import com.literary.utils.UserContext;
import com.literary.vo.DraftVO;
import org.springframework.beans.BeanUtils;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;

import java.util.List;
import java.util.stream.Collectors;

@Service
public class DraftServiceImpl extends ServiceImpl<ArticleDraftMapper, ArticleDraft> implements DraftService {

    @Autowired
    private CircleMapper circleMapper;

    @Override
    public Long saveDraft(DraftDTO dto) {
        Long userId = UserContext.getUserId();
        
        ArticleDraft draft;
        if (dto.getId() != null) {
            draft = getById(dto.getId());
            if (draft == null || !draft.getUserId().equals(userId)) {
                throw new RuntimeException("草稿不存在");
            }
        } else {
            draft = new ArticleDraft();
            draft.setUserId(userId);
        }
        
        draft.setArticleId(dto.getArticleId());
        draft.setTitle(dto.getTitle());
        draft.setContent(dto.getContent());
        draft.setSummary(dto.getSummary());
        draft.setCoverImage(dto.getCoverImage());
        draft.setTags(dto.getTags());
        draft.setCircleId(dto.getCircleId());
        
        saveOrUpdate(draft);
        return draft.getId();
    }

    @Override
    public DraftVO getDraft(Long id) {
        ArticleDraft draft = getById(id);
        if (draft == null) {
            return null;
        }
        return convertToVO(draft);
    }

    @Override
    public DraftVO getLatestDraft() {
        Long userId = UserContext.getUserId();
        ArticleDraft draft = lambdaQuery()
                .eq(ArticleDraft::getUserId, userId)
                .orderByDesc(ArticleDraft::getUpdateTime)
                .last("LIMIT 1")
                .one();
        return draft != null ? convertToVO(draft) : null;
    }

    @Override
    public List<DraftVO> getMyDrafts() {
        Long userId = UserContext.getUserId();
        return lambdaQuery()
                .eq(ArticleDraft::getUserId, userId)
                .orderByDesc(ArticleDraft::getUpdateTime)
                .list()
                .stream()
                .map(this::convertToVO)
                .collect(Collectors.toList());
    }

    @Override
    public void deleteDraft(Long id) {
        Long userId = UserContext.getUserId();
        ArticleDraft draft = getById(id);
        if (draft != null && draft.getUserId().equals(userId)) {
            removeById(id);
        }
    }

    private DraftVO convertToVO(ArticleDraft draft) {
        DraftVO vo = new DraftVO();
        BeanUtils.copyProperties(draft, vo);
        
        if (draft.getCircleId() != null) {
            Circle circle = circleMapper.selectById(draft.getCircleId());
            if (circle != null) {
                vo.setCircleName(circle.getName());
            }
        }
        
        return vo;
    }
}

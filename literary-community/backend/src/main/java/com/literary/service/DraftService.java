package com.literary.service;

import com.baomidou.mybatisplus.extension.service.IService;
import com.literary.dto.DraftDTO;
import com.literary.entity.ArticleDraft;
import com.literary.vo.DraftVO;

import java.util.List;

public interface DraftService extends IService<ArticleDraft> {
    
    Long saveDraft(DraftDTO dto);
    
    DraftVO getDraft(Long id);
    
    DraftVO getLatestDraft();
    
    List<DraftVO> getMyDrafts();
    
    void deleteDraft(Long id);
}

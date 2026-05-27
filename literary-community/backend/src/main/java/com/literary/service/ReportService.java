package com.literary.service;

import com.baomidou.mybatisplus.extension.service.IService;
import com.literary.common.PageResult;
import com.literary.dto.ReportDTO;
import com.literary.entity.Report;
import com.literary.vo.ReportVO;

public interface ReportService extends IService<Report> {

    void submit(ReportDTO dto);

    PageResult<ReportVO> getPageList(Integer page, Integer size, Integer status);

    void handle(Long id, Integer status, String handleResult);
}

package com.literary.mapper;

import com.baomidou.mybatisplus.core.mapper.BaseMapper;
import com.literary.entity.Category;
import org.apache.ibatis.annotations.Mapper;

@Mapper
public interface CategoryMapper extends BaseMapper<Category> {
}

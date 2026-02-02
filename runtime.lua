-- This is the runtime of Funca

local __FUNCA_ADD_OP = function(left, right)
    if left == nil then error("Error: '+' operator expect 2 input left missing.", 2) end
    if right == nil then error("Error: '+' operator expect 2 input, right missing.", 2) end
    if type(left)=='number' and type(right)=='number' then 
        return left + right
    end
    -- TODO: 
    -- unreachable
    error('Error: Cannot reach any cases', 2)
end

local __FUNCA_SUB_OP = function(left, right)
    if left == nil then error("Error: '-' operator expect 2 input, but left missing.", 2) end
    if right == nil then error("Error: '-' operator expect 2 input, but right missing.", 2) end
    if type(left)=='number' and type(right)=='number' then
        return left - right
    end
    -- TODO: Maybe we can using this operator to replace the `neg` operator.
    -- unreachable
    error("Error: Cannot reach any cases", 2)
end

local __FUNCA_MUL_OP = function(left, right)
    if left == nil then error("Error: '*' operator expect 2 input, but left missing.", 2) end
    if right == nil then error("Error: '*' operator expect 2 input, but right missing.", 2) end
    if type(left)=='number' and type(right)=='number' then
        return left*right
    end
    -- unreachable
    error("Error: Cannot reach any cases", 2)
end

local __FUNCA_DIV_OP = function(left, right)
    if left == nil then error("Error: '/' operator expect 2 input, but left missing.", 2) end
    if right == nil then error("Error: '/' operator expect 2 input, but right missing.", 2) end
    if type(left)=='number' and type(right)=='number' then
        return left/right
    end
    -- unreachable
    error("Error: Cannot reach any cases", 2)
end

local __FUNCA_EQ_OP = function(left, right) -- `==` operator.
    return left == right
end

local __FUNCA_LRG_OP = function(left, right) -- `>` operator.
    return left > right
end

local __FUNCA_LES_OP = function(left, right) -- '<' operator.
    return left < right
end

local __FUNCA_LRGE_OP = function(left, right) -- '>=' operator.
    return left >= right
end

local __FUNCA_LESE_OP = function(left, right) -- '<=' operator.
    return left <= right
end

local __FUNCA_NE_OP = function(left, right) -- '!=' operator.
    return left~=right
end

local __FUNCA_NEG_OP = function(left, right) -- `neg` operator.
    return -right 
end

local __FUNCA_LIST_OP = function(left, right) -- `#` operator.
    -- TODO
    if left == nil then 
        return {right} 
    end
    if type(left)=="table" then
        left[#left+1] = right
        return left
    else
        return {left, right}
    end 
end

local __FUNCA_ISTRUE = function(expr)
    -- This function will determine the input is 'true' or 'false'
    return expr
end

local __FUNCA_AND_OP = function(left, right)
    return left and right
end

local __FUNCA_OR_OP = function(left, right)
    return left or right
end

local __FUNCA_NOT_OP = function(left, right)
    return not right
end

local __FUNCA_CALL = function(left_value, operator, right_value)
    -- operator is a function 
    print(left_value, operator, right_value)
    return operator(left_value, right_value)
end
local __FUNCA_INDEX = function(left, index)
    -- TODO
    if type(left)~='table' then return left end
    return left[index+1]
end
-- constant value
local __FUNCA_OBJ = setmetatable({}, {
    __len = function(self)
        if type(self.__len)=='function' then return self.__len(self) end
        -- TODO if self.__len not a function what should we do here?
        return nil
    end,
    __newindex = function(self, key, value)
        if type(key)=="number" then rawset(self, key+1, value) 
        else rawset(self, key, value) end
        return nil
    end,
    __index = function(self, key)
        if type(key)=='number' then return rawget(self, key+1) 
        else return rawget(self, key) end
        -- unreachable
        return
    end,
})
local obj = __FUNCA_OBJ
local function dump(o)
    -- print table in a perfect way
    if type(o) == 'table' then
        local s = '{ '
        for k,v in pairs(o) do
            if type(k) ~= 'number' then k = '"'..k..'"' end
            s = s .. '['..k..'] = ' .. dump(v) .. ','
        end
        return s .. '} '
    else
        return tostring(o)
    end
end
local lprint = function(left, right) 
    if type(left)=="table" then
        print(dump(left))
    else
        print(left) 
    end
    return left 
end
local rprint = function(left, right)
    if type(right)=="table" then
        print(dump(right))
    else
        print(right)
    end
    return right 
end
local mod = function(left, right) return left%right end
local runpass = function(left, right)
    --right is a function , left is the value
    right(left, nil)
    return left
end
local rpass = function(left, right)
    return right
end
local lpass = function(left, right)
    return left
end

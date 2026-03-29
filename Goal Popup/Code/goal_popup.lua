obs = obslua

-- Name of the group that contains all relevant sources
local group_name = "Goal Popup"

-- Duration to show the goal popup (in milliseconds)
local display_duration = 6000  -- 5 seconds

-- Flag to track if the popup is currently visible
local is_visible = false

-- Function to set the visibility of the group
function set_group_visibility(visible)
    local scene = obs.obs_frontend_get_current_scene()
    local scene_as_source = obs.obs_scene_from_source(scene)
    local group = obs.obs_scene_find_source(scene_as_source, group_name)

    if group ~= nil then
        obs.obs_sceneitem_set_visible(group, visible)
    end

    obs.obs_source_release(scene)
end

-- Function to hide the group
function hide_goal_popup()
    set_group_visibility(false)
    is_visible = false
    obs.timer_remove(hide_goal_popup)
end

-- Function to show the group
function show_goal_popup()
    if not is_visible then
        set_group_visibility(true)
        is_visible = true
        obs.timer_add(hide_goal_popup, display_duration)
    end
end

-- Callback function for the hotkey
function on_hotkey_pressed(pressed)
    if pressed then
        show_goal_popup()
    end
end

-- Register the hotkey
function script_load(settings)
    hotkey_id = obs.obs_hotkey_register_frontend("goal_popup_trigger", "Trigger Goal Popup", on_hotkey_pressed)
    local hotkey_save_array = obs.obs_data_get_array(settings, "goal_popup_trigger")
    obs.obs_hotkey_load(hotkey_id, hotkey_save_array)
    obs.obs_data_array_release(hotkey_save_array)
end

-- Save the hotkey
function script_save(settings)
    local hotkey_save_array = obs.obs_hotkey_save(hotkey_id)
    obs.obs_data_set_array(settings, "goal_popup_trigger", hotkey_save_array)
    obs.obs_data_array_release(hotkey_save_array)
end
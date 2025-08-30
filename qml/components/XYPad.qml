import QtQuick 2.15
import QtQuick.Controls 2.15
import "../Theme.qml" as Theme

Item {
    id: root
    property real xValue: 0.5
    property real yValue: 0.5
    width: 150
    height: 150

    Rectangle {
        anchors.fill: parent
        radius: 8
        color: Theme.panel
        border.color: Theme.border
    }

    Rectangle {
        id: handle
        width: 12
        height: 12
        radius: 6
        color: Theme.teal
        x: xValue * (root.width - width)
        y: (1 - yValue) * (root.height - height)
    }

    MouseArea {
        anchors.fill: parent
        onPositionChanged: update(mouse.x, mouse.y)
        onPressed: update(mouse.x, mouse.y)
        function update(x, y) {
            root.xValue = Math.max(0, Math.min(1, x / root.width))
            root.yValue = Math.max(0, Math.min(1, 1 - y / root.height))
            handle.x = root.xValue * (root.width - handle.width)
            handle.y = (1 - root.yValue) * (root.height - handle.height)
        }
    }
}
